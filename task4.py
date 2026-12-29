# Task 4: Search the file contents

search_term = input("Enter a customer name, category, status, or code to search: ").strip()

if not search_term:
    print("Error: Search term cannot be empty. Please enter a keyword.")
else:
    search_lower = search_term.lower()
    matches = []

    with open("records.txt", "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if clean_line and search_lower in clean_line.lower():
                matches.append(clean_line)

    if matches:
        print(f"Found {len(matches)} matching record(s):")
        for match in matches:
            print(match)
    else:
        print("No matching records")
