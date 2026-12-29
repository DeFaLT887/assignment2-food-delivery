# Task 3: Keep data after closing the file

with open("records.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

# Process the saved lines outside the 'with' block after the file is closed.
records = []
for line in lines:
    clean_line = line.strip()
    if not clean_line:
        continue

    name, category, status, value_str, code = clean_line.split(";")
    record = {
        "name": name,
        "category": category,
        "status": status,
        "value": int(value_str),
        "code": code,
    }
    records.append(record)

print("=== Parsed Food Delivery Records ===")
print(records)
