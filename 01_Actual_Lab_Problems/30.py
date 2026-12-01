"""Write a Python dictionary to a CSV file, read the CSV and display its content."""

import csv

file_name = input("Enter CSV file name: ")
count = int(input("Enter number of key-value pairs: "))

data = {}
for i in range(count):
    key = input(f"Enter key {i + 1}: ")
    value = input(f"Enter value for {key}: ")
    data[key] = value

with open(file_name, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=data.keys())
    writer.writeheader()
    writer.writerow(data)

print("\nCSV file content:")
with open(file_name, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row)
