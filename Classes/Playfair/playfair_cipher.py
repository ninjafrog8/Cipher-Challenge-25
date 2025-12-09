from Classes.Substitution.substitution_decoder import *
from Classes.Ciphers import *
from Classes.Vigenere.vigenere_decoder import *
from Classes.Transposition.transposition_cipher_decoder import *


def key_as_matrix(key):
    key = plaintext(key, True)

    out_key = ""
    for char in key:
        c = char
        if c == "J": c = "I"

        if not c in out_key:
            out_key += c


    for char in get_alphabet():
        if not char in out_key and char != "J":
            out_key += char

    matrix = [[out_key[(5 * y) + x] for x in range(5)] for y in range(5)]

    return matrix

def rectangle_as_string(matrix):
    return "\n".join(["".join(line) for line in matrix])

def print_rectangle(matrix):
    print(rectangle_as_string(matrix))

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

    char = char.replace("J", "I")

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

def playfair_decrypt_matrix(text, key : list[list[str]]):
    return playfair_transform_matrix(text, key, True)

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

DIGRAPH_FREQ = {
    "TH": 1.52,
    "HE": 1.28,
    "IN": 0.94,
    "ER": 0.94,
    "AN": 0.82,
    "RE": 0.68,
    "ND": 0.63,
    "AT": 0.59,
    "ON": 0.57,
    "NT": 0.56,
    "HA": 0.56,
    "ES": 0.56,
    "ST": 0.55,
    "EN": 0.55,
    "ED": 0.53,
    "TO": 0.52,
    "IT": 0.50,
    "OU": 0.50,
    "EA": 0.47,
    "HI": 0.46,
    "IS": 0.46,
    "OR": 0.43,
    "TI": 0.34,
    "AS": 0.33,
    "TE": 0.27,
    "ET": 0.19,
    "NG": 0.18,
    "OF": 0.16,
    "AL": 0.09,
    "DE": 0.09,
    "SE": 0.08,
    "LE": 0.08,
    "SA": 0.06,
    "SI": 0.05,
    "AR": 0.04,
    "VE": 0.04,
    "RA": 0.04,
    "LD": 0.02,
    "UR": 0.02
}
def score_text(text, remove_char = ""):
    text = plaintext(text).replace(remove_char, "")

    score = 0

    for pair, frequency in list(DIGRAPH_FREQ.items()):
        count = text.count(pair)
        score += count * frequency

    return score

import numpy as np
from random import randint as ri
from random import choice

def r5():
    return ri(0,4)

def two_nums():
    num1 = r5()
    num2 = choice([x for x in range(5) if x != num1])

    return num1, num2

def insert(s, index, value):
    return s[:index] + value + s[index:]
def fill_spaces(original, new):
    out = ""

    queue = [x for x in new]

    for char in plaintext(original, False):
        if char == " ":
            out += " "
        else:
            out += queue.pop(0)

    return out

extra_words = [
    "PRESIDENT",
    "OFFICE",
    "THADDEUS",
    "TENURE",
    "HOUSE",

    "BABBAGE",
    "CHARLES",
    "DICKENS",
    "WHEATLEY",
    "GRENVILLE",
    "DODGE",
    "MOLINARO",
]

def crack(text, start_key = list[list[int]]):
    start_text = plaintext(text, False)

    best_key = np.array(start_key)
    best_key = np.random.permutation(best_key.flatten()).reshape(5, 5)



    last_score = score_text(start_text)

    attempts = 0

    while True:
        # current_key = transform_key_randomly(best_key.copy(), attempts < 100)

        current_key = best_key.copy()
        for i in range(3):
            current_key = transform_key_randomly(current_key, True)

        transformed = playfair_decrypt_matrix(start_text, current_key.tolist())
        prettier = fill_spaces(start_text, transformed.replace(" ", ""))

        # score = score_text(transformed)
        score = search_for_hits(prettier, extra_words)

        if score > last_score:
            best_key = current_key
            last_score = score

            print(attempts)
            pretty_print(fill_spaces(start_text, transformed.replace(" ", "")))
            print(score)
            print_rectangle(best_key)

        attempts += 1



def swap_rows(grid : np.ndarray, row1, row2):
    grid[[row1, row2]] = grid[[row2, row1]]
    return grid#

def swap_columns(grid : np.ndarray, col1, col2):
    grid[:, [col1, col2]] = grid[:, [col2, col1]]
    return grid

def swap_values(x1, x2, y1, y2, grid : np.ndarray):
    grid[x1, y1], grid[x2, y2] = grid[x2, y2], grid[x1, y1]
    return grid

def roll_column(grid : np.ndarray, col):
    return np.roll(grid, col, axis=1)

def roll_row(grid : np.ndarray, row):
    return np.roll(grid, row, axis=0)

def transform_key_randomly(npkey : np.ndarray, big = False) -> np.ndarray:
    start = 0 if big else 3

    operation = ri(start, 7)

    num1, num2 = two_nums()

    match operation:

        case 0:
            npkey = np.rot90(npkey, k=ri(1, 3), axes=(0, 1))
        case 1:
            npkey = np.flip(npkey, axis=0)
        case 2:
            npkey = np.flip(npkey, axis=1)

        case 3:
            # print(f"ROWS {num1} AND {num2}")
            #
            # print_rectangle(npkey)
            # npkey[[num1, num2]] = npkey[[num2, num1]]
            npkey = swap_rows(npkey, num1, num2)

            # print_rectangle(npkey)

        case 4:

            # print(f"COLUMNS {num1} AND {num2}")
            #
            # print_rectangle(npkey)
            npkey = swap_columns(npkey, num1, num2)
            # print_rectangle(npkey)


        case 5:

            x1, x2, y1, y2 = [r5() for _ in range(4)]


            # print(f"SWAP X{x1} AND X{x2} AND Y{y1} AND Y{y2}")

            # print_rectangle(npkey)

            npkey = swap_values(x1, x2, y1, y2, npkey)

            # print_rectangle(npkey)

            # npkey = npkey.T

        case 6:
            npkey = roll_column(npkey, num1)

        case 7:
            npkey = roll_row(npkey, num1)

        # case 8:


    return npkey

def test():
    text = "hide the gold in the tree stump"
    key = key_as_matrix("PLAYFAIR EXAMPLE")

    transformed = playfair_transform_matrix(text, key)

    print(transformed)

    print(plaintext(playfair_transform_matrix(transformed, key, True)))

def playfair_display(transformed, original_text, key, score):
    pretty_print(fill_spaces(original_text, transformed.replace(" ", "")))
    print(score)
    print_rectangle(key)

def playfair_display_auto(text, key, score):
    transformed = playfair_decrypt_matrix(text, key)
    playfair_display(transformed, text, key, score)

# test()

# def test_transforms

