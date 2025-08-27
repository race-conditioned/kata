// go: implement pipeline stages, chaining transformations with channels

package main

import "fmt"

func gen(nums ...int) <-chan int {
	out := make(chan int)
	go func() {
		for _, n := range nums {
			out <- n
		}
		close(out)
	}()
	return out
}

func multiply(in <-chan int, factor int) <-chan int {
	out := make(chan int)
	go func() {
		for n := range in {
			out <- n * factor
		}
		close(out)
	}()
	return out
}

func add(in <-chan int, value int) <-chan int {
	out := make(chan int)
	go func() {
		for n := range in {
			out <- n + value
		}
		close(out)
	}()
	return out
}

func main() {
	// pipeline: numbers -> multiply by 2 -> add 1
	for n := range add(multiply(gen(1, 2, 3, 4), 2), 1) {
		fmt.Println(n)
	}
}
