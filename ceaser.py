def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result


def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


print("=== Caesar Cipher ===")

choice = input("Type E to encrypt or D to decrypt: ").upper()
text = input("Enter your message: ")
shift = int(input("Enter the key (a number from 1 to 25): "))

if choice == "E":
    print("Result:", caesar_encrypt(text, shift))
elif choice == "D":
    print("Result:", caesar_decrypt(text, shift))
else:
    print("Invalid choice. Please type E or D.")




