// go: implement fan-out pattern, multiple workers consuming from one channel

package main

import (
	"fmt"
	"sync"
	"time"
)

func worker(id int, jobs <-chan int, wg *sync.WaitGroup) {
	defer wg.Done()
	for j := range jobs {
		fmt.Printf("worker %d processing job %d\n", id, j)
		time.Sleep(200 * time.Millisecond)
	}
}

func main() {
	jobs := make(chan int, 5)
	var wg sync.WaitGroup

	// Start multiple workers (fan-out)
	for w := 1; w <= 3; w++ {
		wg.Add(1)
		go worker(w, jobs, &wg)
	}

	// Send jobs
	for j := 1; j <= 5; j++ {
		jobs <- j
	}
	close(jobs)

	wg.Wait()
}
