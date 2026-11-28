class VigenereCipher:
    """Vigenere cipher: each letter is shifted by the matching letter of the repeated keyword."""
    offset = ord('A')

    def __init__(self, keyword: str):
        self.keyword = keyword.upper()

    def __shift_letter(self, letter: str, shift: int, forward: bool):
        """Shift one uppercase letter forward or backward by shift, wrapping with mod 26."""
        #ported
        letter_index = ord(letter) - self.offset
        if forward:
            letter_index += shift
        else:
            letter_index -= shift

        letter_index %= 26
        shifted_letter = chr(letter_index + self.offset)
        
        return shifted_letter

    def __generate_shift_list(self, plaintext_length: int):
        """TODO: Return the shift (0-25) for each position, from the keyword repeated to plaintext_length letters."""
        shift_list = []

        for i in range(plaintext_length):
            keywordLetter = self.keyword[i % len(self.keyword)]
            numShift = ord(keywordLetter) - self.offset
            shift_list.append(numShift)

        return shift_list

    def encrypt(self, plaintext: str):
        """TODO: Uppercase, strip non-letters, then shift each letter forward by its keyword shift."""
        ciphertext = ''
        plaintext = plaintext.upper()
     
        newPlaintext = ""
        for char in plaintext:
            if char.isalpha():
                newPlaintext += char

        shift_list = self.__generate_shift_list(len(newPlaintext))
        for i in range(len(newPlaintext)):
            ciphertext += self.__shift_letter(newPlaintext[i], shift_list[i], True)

        return ciphertext

    def decrypt(self, ciphertext: str):
        """TODO: Uppercase, strip non-letters, then shift each letter backward by its keyword shift."""
        plaintext = ''
        ciphertext = ciphertext.upper()
        
        newCiphertext = ""
        for char in ciphertext:
            if char.isalpha():
                newCiphertext += char

        shift_list = self.__generate_shift_list(len(newCiphertext))
        for i in range(len(newCiphertext)):
            plaintext += self.__shift_letter(newCiphertext[i], shift_list[i], False)

        return plaintext

def main():
    vig_cipher = VigenereCipher('smarties')
    ciphertext = vig_cipher.encrypt("The quick brown fox jumps over the lazy dog")
    plaintext = vig_cipher.decrypt(ciphertext)
    assert plaintext == 'THEQUICKBROWNFOXJUMPSOVERTHELAZYDOG'

if __name__ == "__main__":
    main()