# Task 1: Read the entire file
# Using 'with' automatically closes the file when the block ends,
# even if an error occurs, preventing resource leaks and forgotten close() calls.

print("=== Food Delivery Order Records ===")

with open("records.txt", "r", encoding="utf-8") as file:
    content = file.read().rstrip()

print(content)
