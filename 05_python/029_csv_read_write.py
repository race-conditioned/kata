# py: write rows to a csv file then read them back with the csv module

import csv


def write_csv(filename: str):
    rows = [
        ["name", "age", "city"],
        ["Alice", 30, "New York"],
        ["Bob", 25, "San Francisco"],
        ["Charlie", 35, "London"],
    ]
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)
    print(f"Wrote {len(rows) - 1} rows to {filename}")


def read_csv(filename: str):
    with open(filename, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        print("Reading CSV:")
        for row in reader:
            print(row)


def read_csv_dict(filename: str):
    with open(filename, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        print("\nReading CSV as dicts:")
        for row in reader:
            print(row)


def main():
    filename = "example_029.csv"
    write_csv(filename)
    read_csv(filename)
    read_csv_dict(filename)


if __name__ == "__main__":
    main()

