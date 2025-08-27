// go: write csv file, read csv file, parse records, handle errors

package main

import (
	"encoding/csv"
	"fmt"
	"os"
)

func check(e error) {
	if e != nil {
		panic(e)
	}
}

func main() {
	// Write CSV
	file, err := os.Create("data.csv")
	check(err)
	defer file.Close()

	writer := csv.NewWriter(file)
	defer writer.Flush()

	header := []string{"id", "name", "email"}
	record1 := []string{"1", "Alice", "alice@example.com"}
	record2 := []string{"2", "Bob", "bob@example.com"}

	check(writer.Write(header))
	check(writer.Write(record1))
	check(writer.Write(record2))

	// Read CSV
	file2, err := os.Open("data.csv")
	check(err)
	defer file2.Close()

	reader := csv.NewReader(file2)
	records, err := reader.ReadAll()
	check(err)

	fmt.Println("CSV records:")
	for _, row := range records {
		fmt.Println(row)
	}
}
