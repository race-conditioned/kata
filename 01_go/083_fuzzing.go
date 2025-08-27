// go: write fuzz test with testing.F, define seed corpus, run fuzzing with go test -fuzz

package main

import (
	"encoding/hex"
	"testing"
)

// Fuzz test for hex encode/decode roundtrip
func FuzzHexRoundTrip(f *testing.F) {
	// Seed corpus
	f.Add([]byte("hello"))
	f.Add([]byte("world"))

	f.Fuzz(func(t *testing.T, orig []byte) {
		enc := hex.EncodeToString(orig)
		dec, err := hex.DecodeString(enc)
		if err != nil {
			t.Fatalf("decode failed: %v", err)
		}
		if string(dec) != string(orig) {
			t.Fatalf("mismatch: got %q want %q", dec, orig)
		}
	})
}
