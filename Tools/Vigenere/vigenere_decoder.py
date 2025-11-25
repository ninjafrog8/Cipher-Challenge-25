from Tools.Ciphers import *

VIGENERE_LOOKUP = [
    [wrap_letter_from_index(i + j) for i in range(alphabet_length())] for j in range(alphabet_length())
]

def print_char_grid(inp):
    print("\n".join(["".join(l) for l in inp]))


def decode_vigenere(inp, key):
    repeated_key = repeat_key(key, len(inp))

    out = ""

    for key_char, crypt_char in zip(repeated_key, inp):
        # x = letter_as_alphabet_index(crypt_char)
        y = letter_as_alphabet_index(key_char)

        row = VIGENERE_LOOKUP[y]

        index = row.index(crypt_char)

        letter = get_alphabet()[index]

        out += letter

    return out
def repeat_key(key, length):
    out = ""

    for i in range(length):
        out += key[i % len(key)]

    return out

