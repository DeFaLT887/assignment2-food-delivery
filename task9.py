# Task 9: Process multiple files safely

def show_file_summary(filename):
    """Read a text file safely and display nonempty line and word counts."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
    except FileNotFoundError:
        print(f"File not found: {filename}")
    else:
        nonempty_lines = [line for line in content.splitlines() if line.strip()]
        word_count = len(content.split())
        print(f"File: {filename}")
        print(f"  Nonempty lines: {len(nonempty_lines)}")
        print(f"  Approximate word count: {word_count}")


files_to_check = [
    "records.txt",
    "delivery_notes.txt",
    "missing_orders.txt",
]

for filename in files_to_check:
    show_file_summary(filename)
    print()
