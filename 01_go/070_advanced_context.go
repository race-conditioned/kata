// go: advanced context — background/todo, with cancel, with timeout, with deadline, with value, cancel chains, goroutine select

package main

import (
	"context"
	"fmt"
	"time"
)

func worker(ctx context.Context, name string) {
	for {
		select {
		case <-ctx.Done():
			fmt.Println(name, "stopping:", ctx.Err())
			return
		default:
			fmt.Println(name, "working...")
			time.Sleep(500 * time.Millisecond)
		}
	}
}

func main() {
	// base contexts
	ctx1 := context.Background()
	ctx2 := context.TODO()
	fmt.Println("Background:", ctx1)
	fmt.Println("TODO:", ctx2)

	// WithCancel
	ctxCancel, cancel := context.WithCancel(context.Background())
	go worker(ctxCancel, "cancelWorker")
	time.Sleep(1 * time.Second)
	cancel() // signal stop
	time.Sleep(500 * time.Millisecond)

	// WithTimeout
	ctxTimeout, cancelTimeout := context.WithTimeout(context.Background(), 1*time.Second)
	defer cancelTimeout()
	go worker(ctxTimeout, "timeoutWorker")
	time.Sleep(2 * time.Second)

	// WithDeadline
	deadline := time.Now().Add(1 * time.Second)
	ctxDeadline, cancelDeadline := context.WithDeadline(context.Background(), deadline)
	defer cancelDeadline()
	go worker(ctxDeadline, "deadlineWorker")
	time.Sleep(2 * time.Second)

	// WithValue
	type key string
	ctxValue := context.WithValue(context.Background(), key("user"), "alice")
	fmt.Println("ctxValue user =", ctxValue.Value(key("user")))

	// Cancellation chain
	parent, parentCancel := context.WithCancel(context.Background())
	child, _ := context.WithCancel(parent)

	go worker(child, "childWorker")
	time.Sleep(1 * time.Second)
	fmt.Println("cancelling parent...")
	parentCancel()
	time.Sleep(500 * time.Millisecond)
}
