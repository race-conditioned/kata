// go: create module, add dependency, run go mod vendor, import vendored package

package main

import (
	"fmt"

	"github.com/google/uuid"
)

func main() {
	// Generate a UUID using an external dependency
	id := uuid.New()
	fmt.Println("Generated UUID:", id)
}
