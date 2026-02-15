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

    if not characters:
        return "Error: No character types selected!"

    password = ""
    for _ in range(length):
        password += random.choice(characters)

    return password


print("===== Random Password Generator =====")

try:
    length = int(input("Enter password length: "))
    if length <= 0:
        print("Length must be greater than 0!")
        exit()

    letters = input("Include letters? (yes/no): ").lower() == "yes"
    numbers = input("Include numbers? (yes/no): ").lower() == "yes"
    symbols = input("Include symbols? (yes/no): ").lower() == "yes"

    password = generate_password(length, letters, numbers, symbols)

    print("\nGenerated Password:", password)

except ValueError:
    print("Please enter a valid number for length!")
