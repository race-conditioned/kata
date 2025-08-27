// go: make a 2 message channel then close it, then range over it
package main

import "fmt"

func main() {
	queue := make(chan string, 2)
	queue <- "one"
	queue <- "two"
	close(queue) // iteration will terminate after the two elements (not block?)

	for elem := range queue {
		fmt.Println(elem)
	}
}

// This example also showed that it’s possible to close a non-empty channel but still have the remaining values be received.
