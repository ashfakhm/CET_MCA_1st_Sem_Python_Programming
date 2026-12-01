"""Read each row from a given CSV file and print it as a list of strings."""

import csv

file_name = input("Enter CSV file name: ")

with open(file_name, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
