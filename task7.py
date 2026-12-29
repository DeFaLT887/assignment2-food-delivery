# Task 7: Handle invalid numeric input

print("Enter details for a new food delivery order (type 'q' for amount to cancel):")
name = input("Customer name: ").strip()
category = input("Food category (sushi/pizza/burgers): ").strip()
status = input("Order status (delivered/cancelled): ").strip()

value = None
while True:
    raw_value = input("Order amount in KZT (or 'q' to cancel): ").strip()
    if raw_value.lower() == "q":
        print("Cancelled. No record was appended.")
        break
    try:
        parsed_value = float(raw_value)
    except ValueError:
        print("Invalid input: please enter a valid number (for example, 5000) or 'q' to cancel.")
        continue

    if parsed_value < 0:
        print("Invalid input: order amount cannot be negative. Please enter 0 or a positive number.")
        continue

    # Store whole numbers cleanly as integers
    value = int(parsed_value) if parsed_value.is_integer() else parsed_value
    break

if value is not None:
    code = input("Order code (e.g., SUS-109): ").strip()
    new_line = f"{name};{category};{status};{value};{code}"

    with open("records.txt", "r", encoding="utf-8") as file:
        existing = file.read()

    prefix = "\n" if existing and not existing.endswith("\n") else ""

    with open("records.txt", "a", encoding="utf-8") as file:
        file.write(f"{prefix}{new_line}\n")

    print(f"Record appended successfully: {new_line}")
