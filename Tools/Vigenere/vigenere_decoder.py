from Tools.Ciphers import *

VIGENERE_LOOKUP = [
    [wrap_letter_from_index(i + j) for i in range(alphabet_length())] for j in range(alphabet_length())
]

# untested
def encode_vigenere_char(inp_char, key_char):
    # untested
    x = letter_as_alphabet_index(key_char)
    y = letter_as_alphabet_index(inp_char)

    return VIGENERE_LOOKUP[y][x]

def symmetric_vigenere_pass(cipher_char, other_char):
    y = letter_as_alphabet_index(other_char)

    row = VIGENERE_LOOKUP[y]

    index = row.index(cipher_char)

    letter = get_alphabet()[index]

    return letter

def print_char_grid(inp):
    print("\n".join(["".join(l) for l in inp]))


def decode_vigenere(inp, key):
    repeated_key = repeat_key(key, len(inp))

    out = ""

    for key_char, crypt_char in zip(repeated_key, inp):
        # use symmetric_vigenere_pass
        y = letter_as_alphabet_index(key_char)

        row = VIGENERE_LOOKUP[y]

        index = row.index(crypt_char)

        letter = get_alphabet()[index]

        out += letter

    return out

def guess_key_from_crib(original, crib):
    key = ""

    for source_char, crib_char in zip(original, crib):
        key += symmetric_vigenere_pass(source_char, crib_char)

    return key


def repeat_key(key, length):
    out = ""

    for i in range(length):
        out += key[i % len(key)]

    return out

def letter_spacing(inp) -> dict[str, list[int]]:
    spacing = {

    }

    for letter in get_alphabet():
        spacing[letter] = single_letter_spacing(inp, letter)

    return spacing

def single_letter_spacing(inp, letter):
    spacing = []

    last = 0
    for i, char in enumerate(inp):
        if char == letter:
            spacing.append(i - last)
            last = i

    return spacing