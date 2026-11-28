
class ShiftCipher:
    """Shift (Caesar) cipher: shifts each letter a fixed number of places; offset is ord('A')."""

    offset = ord('A')

    def __init__(self, shift: int):
        self.shift = shift

    def __shift_letter(self, letter: str, forward: bool):
        """TODO: Shift one uppercase letter forward or backward by self.shift, wrapping with mod 26."""
        letter_index = ord(letter) - self.offset
        if forward:
            letter_index += self.shift
        else:
            letter_index -= self.shift

        letter_index %= 26
        shifted_letter = chr(letter_index + self.offset)
        return shifted_letter

    def encrypt(self, plaintext: str):
        """TODO: Uppercase the plaintext and shift each letter forward; leave spaces/punctuation as is."""
        ciphertext = ''
        plaintext = plaintext.upper()

        for char in plaintext:
            if char.isalpha():
                ciphertext += self.__shift_letter(char, True)
            else:
                ciphertext += char

        return ciphertext

    def decrypt(self, ciphertext: str):
        """TODO: Uppercase the ciphertext and shift each letter backward; leave spaces/punctuation as is."""
        plaintext = ''
        ciphertext = ciphertext.upper()

        for char in ciphertext:
            if char.isalpha():
                plaintext += self.__shift_letter(char, False)
            else:
                plaintext += char
        return plaintext

def main():
    shift_cipher = ShiftCipher(3)
    assert shift_cipher.encrypt('A') == 'D'
    assert shift_cipher.decrypt('B') == 'Y'
    ciphertext = shift_cipher.encrypt('The quick brown fox jumps over the lazy dog')
    plaintext = shift_cipher.decrypt(ciphertext)
    assert plaintext == 'THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG'

if __name__ == "__main__":
    main()
