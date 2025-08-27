// go: encode bytes to hex string, decode hex string back to bytes, use hex dumper

package main

import (
	"encoding/hex"
	"fmt"
	"os"
)

func main() {
	data := []byte("hello world")

	// Encode to hex string
	hexStr := hex.EncodeToString(data)
	fmt.Println("Encoded:", hexStr)

	// Decode back to bytes
	decoded, err := hex.DecodeString(hexStr)
	if err != nil {
		panic(err)
	}
	fmt.Println("Decoded:", string(decoded))

	// Hex dump to writer
	fmt.Println("Hex dump:")
	dumper := hex.Dumper(os.Stdout)
	defer dumper.Close()
	dumper.Write(data)
}
