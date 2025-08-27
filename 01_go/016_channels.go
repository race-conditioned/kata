// go: write a channel that takes a message in a goroutine anon func, then receive it and print it.
package main

import "fmt"

func main() {
	messages := make(chan string)

	go func() { messages <- "ping" }()

	msg := <-messages
	fmt.Println(msg)
}
