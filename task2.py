# Task 2: Read line by line
# Reading line by line is useful for large files because it loads only one line
# into memory at a time instead of the entire file at once.

print("=== Food Delivery Orders (Numbered) ===")

with open("records.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        clean_line = line.strip()
        if clean_line:
            print(f"{number}. {clean_line}")
