import random
import string

def generate_password(length, use_letters, use_numbers, use_symbols):
    characters = ""

    if use_letters:
        characters += string.ascii_letters
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if characters == "":
        return "Please select at least one option!"

    password = ""
    for i in range(length):
        password += random.choice(characters)

    return password


print("=== Password Generator ===")

length = int(input("Enter password length: "))

print("Include Letters? (y/n): ")
letters = input().lower() == 'y'

print("Include Numbers? (y/n): ")
numbers = input().lower() == 'y'

print("Include Symbols? (y/n): ")
symbols = input().lower() == 'y'

result = generate_password(length, letters, numbers, symbols)

print("Generated Password:", result)
