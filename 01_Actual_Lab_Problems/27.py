"""Copy odd lines of one file to another."""

source_file = input("Enter source file name: ")
destination_file = input("Enter destination file name: ")

with open(source_file, "r", encoding="utf-8") as src, open(
    destination_file, "w", encoding="utf-8"
) as dst:
    for line_number, line in enumerate(src, start=1):
        if line_number % 2 != 0:
            dst.write(line)

print("Odd lines copied successfully.")
