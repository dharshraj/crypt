
# Monoalphabetic Substitution Cipher

key = "CIPHER"

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# Generate cipher alphabet
cipher_alphabet = ""

for ch in key + alphabet:
    if ch not in cipher_alphabet:
        cipher_alphabet += ch

print("Plain Alphabet :", alphabet)
print("Cipher Alphabet:", cipher_alphabet)

# Encryption
message = input("\nEnter plaintext: ").upper()

encrypted = ""

for ch in message:
    if ch in alphabet:
        index = alphabet.index(ch)
        encrypted += cipher_alphabet[index]
    else:
        encrypted += ch

print("Encrypted Text:", encrypted)

# Decryption
decrypted = ""

for ch in encrypted:
    if ch in cipher_alphabet:
        index = cipher_alphabet.index(ch)
        decrypted += alphabet[index]
    else:
        decrypted += ch

print("Decrypted Text:", decrypted)
