// go: make a simple function that prints over a range of 3, then use it direct and use it in a goroutine. then use an anon func to print a message in a go routine. then sleep, then print done.
package main

import (
	"fmt"
	"time"
)

func f(from string) {
	for i := range 3 {
		fmt.Println(from, ":", i)
	}
}

func main() {
	f("direct")

	go f("goroutine")

	go func(msg string) {
		fmt.Println(msg)
	}("going")

	time.Sleep(time.Second)
	fmt.Println("done")
}
