from pathlib import Path

path = Path('/Users/hehnv/OneDrive/Desktop/python/ch. 10 (files&Exceptions)/guests.txt')
users = ''

while True:
    user = input("Enter your name (Type done to exit): ")
    if user.lower() == "done":
        print("\nThankYou")
        break
    users += f"{user.title()}\n"
    # Append the user's name to the file
    with path.open(mode='a') as file: #*Using path.open(mode='a') opens the file in append mode, which adds new content to the end of the file without removing existing data.
        file.write(f"{user.title()}\n")

#*To make the file append new entries instead of overwriting the existing ones, you should use the open function with the a (append) mode

