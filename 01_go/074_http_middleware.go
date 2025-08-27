// go: create http middleware functions, wrap handlers, chain multiple middlewares

package main

import (
	"fmt"
	"log"
	"net/http"
	"time"
)

// Middleware type: takes a handler, returns a handler
type Middleware func(http.Handler) http.Handler

// Logging middleware
func logging(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		start := time.Now()
		log.Printf("Started %s %s", r.Method, r.URL.Path)
		next.ServeHTTP(w, r)
		log.Printf("Completed in %v", time.Since(start))
	})
}

// Header middleware
func withHeader(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("X-App", "kata-demo")
		next.ServeHTTP(w, r)
	})
}

// Chain helper
func chain(h http.Handler, m ...Middleware) http.Handler {
	for i := len(m) - 1; i >= 0; i-- {
		h = m[i](h)
	}
	return h
}

// Final handler
func hello(w http.ResponseWriter, r *http.Request) {
	fmt.Fprintln(w, "Hello, middleware world!")
}

func main() {
	finalHandler := http.HandlerFunc(hello)
	http.Handle("/", chain(finalHandler, logging, withHeader))

	log.Println("Serving on :8090")
	http.ListenAndServe(":8090", nil)
}
