import random
import string
def generate_password(min_length, numbers = True, special_characters = True):
    letter = string.ascii_letters
    digits = string.digits
    special = string.punctuation
    character = letter
    if numbers :
        character += digits
    if special_characters:
        character += special
    password = ""
    meet_criteria = False
    has_number = False
    has_special = False
    while not meet_criteria or len(password) < min_length:
        new_char = random.choice(character)
        password += new_char
        if new_char in digits:
            has_number = True
        elif new_char in special:
            has_special = True
        meet_criteria = True
        if numbers:
            meet_criteria = has_number
        if special_characters:
            meet_criteria = meet_criteria and has_special
    return password

min_length = int(input("Enter the minimum length of the password: "))
include_numbers = input("Include numbers? (y/n): ").lower() == 'y'
include_special_characters = input("Include special characters? (y/n): ").lower() == 'y'
generated_password = generate_password(min_length, include_numbers, include_special_characters)
print("Generated Password:", generated_password)
