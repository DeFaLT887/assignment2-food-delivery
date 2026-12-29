# Task 6: Append a new record
# Using mode "w" instead of "a" would overwrite the entire file and erase
# all existing food delivery records before writing the new one.

print("Enter details for a new food delivery order:")
name = input("Customer name: ").strip()
category = input("Food category (sushi/pizza/burgers): ").strip()
status = input("Order status (delivered/cancelled): ").strip()
value = input("Order amount (KZT): ").strip()
code = input("Order code (e.g., PIZ-109): ").strip()

new_line = f"{name};{category};{status};{value};{code}"

# Ensure the appended record starts on a new line if the file does not end with one.
with open("records.txt", "r", encoding="utf-8") as file:
    existing = file.read()

prefix = "\n" if existing and not existing.endswith("\n") else ""

with open("records.txt", "a", encoding="utf-8") as file:
    file.write(f"{prefix}{new_line}\n")

print("\nUpdated records.txt contents:")
with open("records.txt", "r", encoding="utf-8") as file:
    print(file.read().rstrip())

print("\nNote: Using mode 'w' instead of 'a' would erase all previous records and overwrite the file.")
