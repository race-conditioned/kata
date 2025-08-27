# awk: Print the sum of the 2nd column on data_01.txt
# Run with: awk -f 01_sum_column.awk data_01.txt

NR > 1 { sum += $2 }   # skip the first line (header), accumulate 2nd column
END { print "Total Score:", sum }
