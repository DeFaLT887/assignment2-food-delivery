# Task 11: Remember a returning user

import json

USERNAME_FILE = "username.json"

try:
    with open(USERNAME_FILE, "r", encoding="utf-8") as file:
        username = json.load(file)
except FileNotFoundError:
    while True:
        username = input("Welcome to Food Delivery Analytics! Please enter your name: ").strip()
        if username:
            break
        print("Name cannot be empty. Please try again.")

    with open(USERNAME_FILE, "w", encoding="utf-8") as file:
        json.dump(username, file, ensure_ascii=False)

    print(f"Nice to meet you, {username}! Your name has been saved.")
else:
    print(f"Welcome back to Food Delivery Analytics, {username}!")
