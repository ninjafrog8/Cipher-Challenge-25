import numpy as np
from random import randint as ri
from random import choice

from Abstract.FrequencyAnalysis.FrequencyAnalysis import search_for_hits
from Classes.Playfair.playfair_cipher import score_text, fill_spaces
from Classes.Playfair.playfair_util import playfair_decrypt_matrix
from Util.general_util import print_rectangle
from Util.Original.print_util import pretty_print
from Util.Original.text_util import plaintext


def r5():
    return ri(0,4)

def two_nums():
    num1 = r5()
    num2 = choice([x for x in range(5) if x != num1])

    return num1, num2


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
            current_key = mutate_key(current_key, True)

        transformed = playfair_decrypt_matrix(start_text, current_key.tolist())
        prettier = fill_spaces(start_text, transformed.replace(" ", ""))

        # score = score_text(transformed)
        score = search_for_hits(prettier)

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

def mutate_key(npkey : np.ndarray, big = False) -> np.ndarray:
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
