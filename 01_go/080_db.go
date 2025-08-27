// go: connect database/sql, create table, insert rows, query rows, scan results

package main

import (
	"database/sql"
	"fmt"
	"log"

	_ "github.com/mattn/go-sqlite3"
)

func main() {
	// Open in-memory SQLite database
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		log.Fatal(err)
	}
	defer db.Close()

	// Create table
	_, err = db.Exec(`CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)`)
	if err != nil {
		log.Fatal(err)
	}

	// Insert rows
	_, err = db.Exec(`INSERT INTO users (name) VALUES (?)`, "Alice")
	if err != nil {
		log.Fatal(err)
	}
	_, err = db.Exec(`INSERT INTO users (name) VALUES (?)`, "Bob")
	if err != nil {
		log.Fatal(err)
	}

	// Query rows
	rows, err := db.Query(`SELECT id, name FROM users`)
	if err != nil {
		log.Fatal(err)
	}
	defer rows.Close()

	fmt.Println("Users:")
	for rows.Next() {
		var id int
		var name string
		err = rows.Scan(&id, &name)
		if err != nil {
			log.Fatal(err)
		}
		fmt.Printf("  %d: %s\n", id, name)
	}
}
