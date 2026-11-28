from exercise1 import ShiftCipher

def main():
    ciphertext = "GurPnrfnepvcurevfernyylrnflgboernx"

    for shift in range(26):
        cipher = ShiftCipher(shift)
        plaintext = cipher.decrypt(ciphertext)
        print(f"Shift {shift}: {plaintext}")

if __name__ == "__main__":
    main()
