#!/usr/bin/env bash # Kata: Count the number of lines in a file
# Run with: ./01_count_lines.sh data_01.txt

if [ $# -eq 0 ]; then
  echo "Usage: $0 filename"
  exit 1
fi

file="$1"
count=$(wc -l <"$file")
echo "Number of lines: $count"
