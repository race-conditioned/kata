// go: build with go build -buildmode=plugin -o myplugin.so 090_plugin.go

package main

import "fmt"

// Exported symbol must be capitalized
var Version = "v1.0.0"

func Hello(name string) {
	fmt.Println("Hello from plugin,", name)
}
