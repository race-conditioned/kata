#!/usr/bin/env bash
# Kata: Use xargs to count the total number of lines across all files
# Run with: cat data_001.txt | ./001-count-lines.sh

xargs wc -l | tail -n 1
