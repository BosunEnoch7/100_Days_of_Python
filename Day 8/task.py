# Day 8: Caesar Cipher

# The logo is shown every time the program starts.
logo = r"""
 ,adPPYba, ,adPPYYba,  ,adPPYba, ,adPPYba, ,adPPYYba, 8b,dPPYba,
a8"     "" ""     `Y8 a8P_____88 I8[    "" ""     `Y8 88P'   "Y8
8b         ,adPPPPP88 8PP"""""""  `"Y8ba,  ,adPPPPP88 88
"8a,   ,aa 88,    ,88 "8b,   ,aa aa    ]8I 88,    ,88 88
 `"Ybbd8"' `"8bbdP"Y8  `"Ybbd8"' `"YbbdP"' `"8bbdP"Y8 88
            88             88
           ""             88
                          88
 ,adPPYba, 88 8b,dPPYba,  88,dPPYba,   ,adPPYba, 8b,dPPYba,
a8"     "" 88 88P'    "8a 88P'    "8a a8P_____88 88P'   "Y8
8b         88 88       d8 88       88 8PP""""""" 88
"8a,   ,aa 88 88b,   ,a8" 88       88 "8b,   ,aa 88
 `"Ybbd8"' 88 88`YbbdP"'  88       88  `"Ybbd8"' 88
              88
              88
"""

# Every letter we can shift, in order.
alphabet = list("abcdefghijklmnopqrstuvwxyz")


def caesar(start_text, shift_amount, cipher_direction):
    """Encode or decode a message by shifting each letter along the alphabet."""
    end_text = ""

    # Decoding is just shifting backwards, so flip the shift to a negative number.
    if cipher_direction == "decode":
        shift_amount *= -1

    for char in start_text:
        # Only shift letters. Numbers, spaces and symbols stay exactly as they are.
        if char.lower() in alphabet:
            position = alphabet.index(char.lower())

            # % 26 wraps around the alphabet (z + 1 goes back to a).
            # It also means a shift of 31 behaves exactly like a shift of 5.
            new_position = (position + shift_amount) % 26
            new_letter = alphabet[new_position]

            # Keep the original capital or small letter.
            end_text += new_letter.upper() if char.isupper() else new_letter
        else:
            end_text += char

    print(f"Here's the {cipher_direction}d result: {end_text}")


print(logo)

should_continue = True
while should_continue:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    if direction not in ("encode", "decode"):
        print("Please type either 'encode' or 'decode'.\n")
        continue

    text = input("Type your message:\n")

    shift_input = input("Type the shift number:\n")
    # Only accept whole numbers (a leading minus sign is allowed).
    if not shift_input.lstrip("-").isdigit():
        print("The shift must be a whole number.\n")
        continue
    shift = int(shift_input)

    # One function does both jobs.
    caesar(start_text=text, shift_amount=shift, cipher_direction=direction)

    # Ask if the user wants another go.
    restart = input("\nType 'yes' if you want to go again. Otherwise type 'no'.\n").lower()
    if restart == "no":
        should_continue = False
        print("Goodbye!")