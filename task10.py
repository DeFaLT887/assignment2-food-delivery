# Task 10: Save and restore JSON data
# Saving data to JSON stores it permanently on disk in a structured text format,
# so the list of dictionaries can be loaded back even after the program stops.

import json

with open("records.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

records = []
for line in lines:
    clean_line = line.strip()
    if not clean_line:
        continue
    name, category, status, value_str, code = clean_line.split(";")
    records.append({
        "name": name,
        "category": category,
        "status": status,
        "value": int(value_str),
        "code": code,
    })

with open("records.json", "w", encoding="utf-8") as json_file:
    json.dump(records, json_file, indent=4, ensure_ascii=False)

with open("records.json", "r", encoding="utf-8") as json_file:
    restored_records = json.load(json_file)

print("=== Restored Records from records.json ===")
for record in restored_records:
    print(record)

total_value = sum(record["value"] for record in restored_records)
print(f"\nNumber of restored records: {len(restored_records)}")
print(f"Total order value: {total_value} KZT")
