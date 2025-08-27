// go: set deadlines on net.Conn, use SetDeadline, SetReadDeadline, SetWriteDeadline

package main

import (
	"fmt"
	"net"
	"time"
)

func main() {
	// Connect to example.com:80
	conn, err := net.Dial("tcp", "example.com:80")
	if err != nil {
		panic(err)
	}
	defer conn.Close()

	// Set a total deadline for both read and write
	conn.SetDeadline(time.Now().Add(2 * time.Second))

	// Try writing a request
	_, err = conn.Write([]byte("GET / HTTP/1.0\r\n\r\n"))
	if err != nil {
		fmt.Println("Write error:", err)
		return
	}

	// Try reading the response
	buf := make([]byte, 1024)
	_, err = conn.Read(buf)
	if err != nil {
		fmt.Println("Read error:", err)
		return
	}
	fmt.Println("Got some data")

	// You can also set read/write deadlines separately
	conn.SetReadDeadline(time.Now().Add(1 * time.Second))
	conn.SetWriteDeadline(time.Now().Add(1 * time.Second))
}
