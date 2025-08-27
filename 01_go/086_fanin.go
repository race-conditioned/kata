// go: implement fan-in pattern, combine results from multiple channels

package main

import (
	"fmt"
)

func producer(nums []int) <-chan int {
	out := make(chan int)
	go func() {
		for _, n := range nums {
			out <- n
		}
		close(out)
	}()
	return out
}

func square(in <-chan int) <-chan int {
	out := make(chan int)
	go func() {
		for n := range in {
			out <- n * n
		}
		close(out)
	}()
	return out
}

func main() {
	c1 := square(producer([]int{1, 2, 3}))
	c2 := square(producer([]int{4, 5, 6}))

	// Fan-in: merge into one channel
	merged := make(chan int)
	go func() {
		for n := range c1 {
			merged <- n
		}
		for n := range c2 {
			merged <- n
		}
		close(merged)
	}()

	for n := range merged {
		fmt.Println(n)
	}
}
