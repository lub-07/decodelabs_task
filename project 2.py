"""
DecodeLabs Cybersecurity Internship - Project 2
Basic Encryption & Decryption (Caesar Cipher)
"""

def caesar_encrypt(text, shift):
    """Encrypt text using Caesar cipher with the given shift key."""
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            encrypted_char = chr((ord(char) - base + shift) % 26 + base)
            result += encrypted_char
        else:
            result += char  # spaces, punctuation, digits unchanged
    return result


def caesar_decrypt(text, shift):
    """Decrypt Caesar cipher text using the same shift key (reverse shift)."""
    return caesar_encrypt(text, -shift)


def display_banner():
    print("=" * 55)
    print("   DecodeLabs — Project 2: Encryption & Decryption")
    print("        Caesar Cipher | Cybersecurity Internship")
    print("=" * 55)


def display_result(label, text):
    print(f"\n  {label}:")
    print(f"  >>> {text}")


def main():
    display_banner()

    while True:
        print("\n  OPTIONS:")
        print("  [1] Encrypt a message")
        print("  [2] Decrypt a message")
        print("  [3] Encrypt + Decrypt (full demo)")
        print("  [4] Exit")

        choice = input("\n  Enter choice (1-4): ").strip()

        if choice == "1":
            text = input("\n  Enter plaintext : ").strip()
            shift = get_shift()
            encrypted = caesar_encrypt(text, shift)
            display_result("Original Text ", text)
            display_result("Encrypted Text", encrypted)
            display_result("Shift Key Used", str(shift))

        elif choice == "2":
            text = input("\n  Enter ciphertext: ").strip()
            shift = get_shift()
            decrypted = caesar_decrypt(text, shift)
            display_result("Ciphertext     ", text)
            display_result("Decrypted Text ", decrypted)
            display_result("Shift Key Used ", str(shift))

        elif choice == "3":
            text = input("\n  Enter plaintext : ").strip()
            shift = get_shift()
            encrypted = caesar_encrypt(text, shift)
            decrypted = caesar_decrypt(encrypted, shift)
            print("\n  " + "-" * 45)
            display_result("Original Text ", text)
            display_result("Encrypted Text", encrypted)
            display_result("Decrypted Back", decrypted)
            display_result("Shift Key Used", str(shift))
            verified = "✓ MATCH" if text == decrypted else "✗ MISMATCH"
            print(f"\n  Verification  : {verified}")
            print("  " + "-" * 45)

        elif choice == "4":
            print("\n  Exiting DecodeLabs Encryption Tool. Stay secure!\n")
            break

        else:
            print("\n  Invalid choice. Please enter 1, 2, 3, or 4.")


def get_shift():
    while True:
        try:
            shift = int(input("  Enter shift key (1-25): ").strip())
            if 1 <= shift <= 25:
                return shift
            print("  Shift must be between 1 and 25.")
        except ValueError:
            print("  Please enter a valid integer.")


if __name__ == "__main__":
    main()
