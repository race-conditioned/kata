// go: use errgroup to run multiple goroutines, collect errors, cancel on first failure

package main

import (
	"context"
	"fmt"
	"net/http"
	"time"

	"golang.org/x/sync/errgroup"
)

func fetch(ctx context.Context, url string) error {
	req, err := http.NewRequestWithContext(ctx, "GET", url, nil)
	if err != nil {
		return err
	}
	resp, err := http.DefaultClient.Do(req)
	if err != nil {
		return err
	}
	defer resp.Body.Close()
	fmt.Println("Fetched:", url, "status:", resp.Status)
	return nil
}

func main() {
	ctx := context.Background()
	g, ctx := errgroup.WithContext(ctx)

	urls := []string{
		"https://golang.org",
		"https://httpbin.org/delay/2", // will delay
		"https://bad.domain.example",  // will fail
	}

	for _, u := range urls {
		url := u // shadow loop var
		g.Go(func() error {
			return fetch(ctx, url)
		})
	}

	// Wait blocks until all are done or first error
	if err := g.Wait(); err != nil {
		fmt.Println("Group finished with error:", err)
	} else {
		fmt.Println("All fetches successful")
	}

	// Show that cancellation propagates
	select {
	case <-ctx.Done():
		fmt.Println("Context canceled:", ctx.Err())
	case <-time.After(1 * time.Second):
		fmt.Println("No cancel triggered")
	}
}
