# Task 12: Refactor your program

import json

DATA_FILE = "records.json"


def load_records(filename=DATA_FILE):
    """Load and return a list of food delivery record dictionaries from a JSON file."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_records(records, filename=DATA_FILE):
    """Save the list of food delivery record dictionaries to a JSON file."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


def collect_new_record():
    """Prompt the user for a new delivery order with numeric validation, or cancel with 'q'."""
    print("\nAdd a new food delivery order (enter 'q' at amount to cancel):")
    name = input("Customer name: ").strip()
    category = input("Food category (sushi/pizza/burgers): ").strip()
    status = input("Order status (delivered/cancelled): ").strip()

    while True:
        raw_value = input("Order amount in KZT (or 'q' to cancel): ").strip()
        if raw_value.lower() == "q":
            print("Adding new record cancelled.")
            return None
        try:
            parsed_value = float(raw_value)
        except ValueError:
            print("Invalid input: please enter a valid number or 'q' to cancel.")
            continue

        if parsed_value < 0:
            print("Invalid input: order amount cannot be negative.")
            continue

        value = int(parsed_value) if parsed_value.is_integer() else parsed_value
        break

    code = input("Order code (e.g., BRG-109): ").strip()
    return {
        "name": name,
        "category": category,
        "status": status,
        "value": value,
        "code": code,
    }


def calculate_summary(records):
    """Calculate count, total, average, minimum, and maximum order values from records."""
    if not records:
        return None

    values = [record["value"] for record in records]
    count = len(records)
    total = sum(values)
    return {
        "count": count,
        "total": total,
        "average": total / count,
        "min": min(values),
        "max": max(values),
    }


def display_summary(summary):
    """Display the formatted food delivery summary, or a message when no records exist."""
    print("\n=== Food Delivery Summary ===")
    if summary is None:
        print("No records available")
        return

    print(f"Number of records: {summary['count']}")
    print(f"Total order value: {summary['total']} KZT")
    print(f"Average order value: {summary['average']:.2f} KZT")
    print(f"Smallest order value: {summary['min']} KZT")
    print(f"Largest order value: {summary['max']} KZT")


def main():
    """Run the Food Delivery Analytics program: load, optionally add, save, and summarize."""
    records = load_records()
    print(f"Loaded {len(records)} record(s) from {DATA_FILE}.")

    choice = input("Do you want to add a new record? (y/n): ").strip().lower()
    if choice == "y":
        new_record = collect_new_record()
        if new_record is not None:
            records.append(new_record)
            save_records(records)
            print("New record saved.")

    summary = calculate_summary(records)
    display_summary(summary)


if __name__ == "__main__":
    main()
