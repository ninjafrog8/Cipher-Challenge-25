from Tools.Substitution.substitution_decoder import *
from Tools.Ciphers import *
from Tools.Vigenere.vigenere_decoder import *
from Tools.Transposition.transposition_cipher_decoder import *


def key_as_matrix(key):
    key = plaintext(key, True)

    out_key = ""
    for char in key:
        if not char in out_key:
            if char == "J": out_key += "I"
            else: out_key += char


    for char in get_alphabet():
        if not char in out_key and char != "J":
            out_key += char

    matrix = [[out_key[(5 * y) + x] for x in range(5)] for y in range(5)]

    return matrix

def rectangle_as_string(matrix):
    return "\n".join(["".join(line) for line in matrix])

def print_rectangle(matrix):
    print(rectangle_as_string(matrix))

print_rectangle(key_as_matrix("PLAYFAIR EXAMPLE"))

def digrams_from_text(text : str, between_padding : str = "X", end_padding : str = "X", replace_j = True):
    out = []

    text = plaintext(text).replace("J", "I" if replace_j else "J")

    i = 0

    while i <= len(text) - 1:
        if i == len(text) - 1:
            out.append(f"{text[i]}{end_padding}")

        else:

            if text[i] == text[i + 1]: # might fall apart if duplicate letters are same as between padding
                new = [x for x in text]
                new.insert(i + 1, between_padding)

                text = "".join(new)

            current = text[i:i+2]
            out.append(current)

        i += 2

    return out


def find_char_in_key(char, key : list[list[str]]) -> tuple[int, int] | None:
    char = plaintext(char)[0]

    if char == "J": char = "I"

    for y, row in enumerate(key):
        if char in row: return row.index(char), y

    return None

def shift_and_wrap(n, offset, wrap = 5):
    return (n + offset) % wrap

def playfair_transform(text, key : str, reverse = False) -> str:
    key = key_as_matrix(key)
    return playfair_transform_matrix(text, key, reverse)

def playfair_decrypt(text, key : str) -> str:
    return playfair_transform(text, key, True)

def playfair_transform_matrix(text, key : list[list[str]], reverse = False):
    digrams = digrams_from_text(text)

    output = ""

    rowcolumn_shift = -1 if reverse else 1

    for a, b in digrams:
        ax, ay = find_char_in_key(a, key)
        bx, by = find_char_in_key(b, key)

        # RECTANGLE
        # | ---> |
        # | <--- |
        if ax != bx and ay != by:
            newa = key[ay][bx]
            newb = key[by][ax]

            output += newa + newb + " "

        # COLUMNS
        # | \/  A |
        # | \/  B |
        # | \/  * |
        elif ax == bx and ay != by:
            neway = shift_and_wrap(ay, rowcolumn_shift)
            newby = shift_and_wrap(by, rowcolumn_shift)

            output += key[neway][bx] + key[newby][bx] + " "

        # ROWS
        # | A -> B -> C |
        elif ax != bx and ay == by:
            newax = shift_and_wrap(ax, rowcolumn_shift)
            newbx = shift_and_wrap(bx, rowcolumn_shift)

            output += key[ay][newax] + key[ay][newbx] + " "

        else:
            Exception("MY ERROR: Invalid digrams (check if pairs are the same)")

    return output

def key_from_digrams(d1 : str, d2 : str):

def test():
    text = "hide the gold in the tree stump"
    key = key_as_matrix("PLAYFAIR EXAMPLE")

    transformed = playfair_transform_matrix(text, key)

    print(transformed)

    print(plaintext(playfair_transform_matrix(transformed, key, True)))

# test()