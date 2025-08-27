// go: defer won’t run with os.Exit, exit with status code
package main

import (
	"fmt"
	"os"
)

func main() {
	defer fmt.Println("!")

	os.Exit(3)
}
