import random
import string
alphabet = list(string.ascii_uppercase)


class SubstitutionCipher:
    """Simple substitution cipher: permutation[i] is the ciphertext letter for alphabet letter i."""
    offset = ord('A')

    def __init__(self, permutation: list):
        self.permutation = permutation

    def encrypt(self, plaintext: str):
        """TODO: Uppercase the plaintext and substitute each letter via the permutation; leave spaces/punctuation as is."""
        ciphertext = ''
        plaintext = plaintext.upper()

        for char in plaintext:
            if char.isalpha():
                alphabet_index = ord(char) - self.offset
                ciphertext += self.permutation[alphabet_index]
            else:
                ciphertext += char

        return ciphertext

    def decrypt(self, ciphertext: str):
        """TODO: Uppercase the ciphertext and reverse the substitution; leave spaces/punctuation as is."""
        plaintext = ''
        ciphertext = ciphertext.upper()

        for char in ciphertext:
            if char.isalpha():
                alphabet_index = self.permutation.index(char)
                plaintext += chr(alphabet_index + self.offset)
            else:
                plaintext += char
                
        return plaintext


def main():
    permutation = alphabet.copy()
    random.shuffle(permutation)
    sub_cipher = SubstitutionCipher(permutation)
    ciphertext = sub_cipher.encrypt('The quick brown fox jumps over the lazy dog')
    plaintext = sub_cipher.decrypt(ciphertext)
    assert plaintext == 'THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG'


if __name__ == "__main__":
    main()
