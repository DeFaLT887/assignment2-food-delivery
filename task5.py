# Task 5: Write a summary file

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

values = [record["value"] for record in records]
record_count = len(records)
total_value = sum(values)
min_value = min(values)
max_value = max(values)

report = (
    "Food Delivery Summary Report\n"
    "============================\n"
    f"Number of records: {record_count}\n"
    f"Total order value: {total_value} KZT\n"
    f"Smallest order value: {min_value} KZT\n"
    f"Largest order value: {max_value} KZT\n"
)

with open("summary.txt", "w", encoding="utf-8") as summary_file:
    summary_file.write(report)

print("Summary written to summary.txt:\n")
print(report.rstrip())
