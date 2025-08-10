#This program is the starter code for the Programming Caesar's Cipher Project. 
# This code is inspired by Cracking Codes with Python: An Introduction to Building and Breaking Ciphers by Al Sweigart https://www.nostarch.com/crackingcodes (BSD Licensed)

# Global variables
possibleCharacters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# Introduction
print("Welcome! This program will encrypt or decrypt your secret message using the Caesar cipher. \n\nWhen creating your message, you may only choose from the following characters: " + possibleCharacters + "\n\nLet's get started!\n")

# Receive user input
initialMessage = input("Enter your message (only capital letters and spaces): ")
key = int(input("Enter your key (number between 1 and 25): "))
mode = input("Would you like to encrypt or decrypt the message? Type 'encrypt' or 'decrypt': ").lower()

# Make sure message is in uppercase
initialMessage = initialMessage.upper()

# Placeholder for result
shiftedMessage = ""

# Encrypt or decrypt the message
for char in initialMessage:
    if char == " ":
        shiftedMessage += " "
    elif char in possibleCharacters:
        currentIndex = possibleCharacters.find(char)

        if mode == "encrypt":
            newIndex = currentIndex + key
        elif mode == "decrypt":
            newIndex = currentIndex - key
        else:
            print("Invalid mode. Please enter 'encrypt' or 'decrypt'.")
            break

        newIndex = newIndex % len(possibleCharacters)

        shiftedMessage += possibleCharacters[newIndex]
    else:
        print("Invalid character found. Please only use capital letters and spaces.")
        break

# Print the shifted message
print("\nYour result is:")
print(shiftedMessage)
