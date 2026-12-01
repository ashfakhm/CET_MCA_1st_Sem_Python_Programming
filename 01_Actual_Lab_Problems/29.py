"""Read specific columns of a given CSV file and print their contents."""

import csv

file_name = input("Enter CSV file name: ")

with open(file_name, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    print("Available columns:", ", ".join(reader.fieldnames))
    columns = [
        col.strip()
        for col in input("Enter column names (comma-separated): ").split(",")
    ]
    for row in reader:
        print([row[col] for col in columns])
