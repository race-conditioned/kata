// go: load plugin .so file, lookup symbols, assert types, call functions

package main

import (
	"fmt"
	"plugin"
)

func main() {
	// Load the plugin .so file
	p, err := plugin.Open("myplugin.so")
	if err != nil {
		panic(err)
	}

	// Lookup a variable
	symVersion, err := p.Lookup("Version")
	if err != nil {
		panic(err)
	}
	version := *symVersion.(*string)
	fmt.Println("Plugin version:", version)

	// Lookup a function
	symHello, err := p.Lookup("Hello")
	if err != nil {
		panic(err)
	}
	hello := symHello.(func(string))
	hello("Go Kata")
}
