// go: use unsafe.Pointer for type conversion, inspect Sizeof Alignof Offsetof

package main

import (
	"fmt"
	"unsafe"
)

type Example struct {
	A int32
	B byte
	C float64
}

func main() {
	var x int32 = 42

	// Take pointer and cast to different type
	p := &x
	fmt.Println("x =", x)

	// Convert int32* to *float32 using unsafe.Pointer
	fp := (*float32)(unsafe.Pointer(p))
	*fp = 3.14
	fmt.Println("x after writing float:", x)

	// Inspect struct layout
	var e Example
	fmt.Println("Sizeof(Example):", unsafe.Sizeof(e))
	fmt.Println("Alignof(Example):", unsafe.Alignof(e))
	fmt.Println("Offsetof(A):", unsafe.Offsetof(e.A))
	fmt.Println("Offsetof(B):", unsafe.Offsetof(e.B))
	fmt.Println("Offsetof(C):", unsafe.Offsetof(e.C))
}
