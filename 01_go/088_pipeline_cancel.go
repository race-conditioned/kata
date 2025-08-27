// go: implement cancellable pipeline with context

package main

import (
	"context"
	"fmt"
	"time"
)

func generator(ctx context.Context) <-chan int {
	out := make(chan int)
	go func() {
		defer close(out)
		i := 0
		for {
			select {
			case <-ctx.Done():
				fmt.Println("generator stopped:", ctx.Err())
				return
			case out <- i:
				i++
				time.Sleep(200 * time.Millisecond)
			}
		}
	}()
	return out
}

func main() {
	ctx, cancel := context.WithTimeout(context.Background(), 1*time.Second)
	defer cancel()

	for n := range generator(ctx) {
		fmt.Println("got:", n)
	}
}
