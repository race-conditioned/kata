// go: enable pprof http handlers, run workload, profile cpu/memory with go tool pprof

package main

import (
	"fmt"
	"net/http"
	_ "net/http/pprof"
	"time"
)

func busyWork() {
	for {
		x := 0
		for i := 0; i < 1e6; i++ {
			x += i
		}
		if x%2 == 0 {
			fmt.Print("") // avoid optimizing out
		}
		time.Sleep(10 * time.Millisecond)
	}
}

func main() {
	// pprof handlers registered on /debug/pprof/
	go func() {
		fmt.Println("pprof listening on :6060")
		http.ListenAndServe("localhost:6060", nil)
	}()

	// run some CPU-intensive work
	busyWork()
}
