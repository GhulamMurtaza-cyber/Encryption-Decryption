def encrypt(text, shift):
    encrypted_text = ""

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')

            encrypted_char = chr(
                (ord(char) - start + shift) % 26 + start
            )

            encrypted_text += encrypted_char
        else:
            encrypted_text += char

    return encrypted_text


def decrypt(text, shift):
    return encrypt(text, -shift)


# Main Program
print("=" * 50)
print("       BASIC ENCRYPTION & DECRYPTION")
print("=" * 50)

text = input("Enter your text: ")

shift = int(input("Enter shift key: "))

# Encryption
encrypted_text = encrypt(text, shift)

# Decryption
decrypted_text = decrypt(encrypted_text, shift)

print("\n" + "=" * 50)
print("RESULT")
print("=" * 50)

print("Original Text   :", text)
print("Encrypted Text  :", encrypted_text)
print("Decrypted Text  :", decrypted_text)

print("=" * 50)