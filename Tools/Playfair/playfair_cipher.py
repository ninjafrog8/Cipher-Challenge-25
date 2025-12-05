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


def encrypt_playfair(text, key : list[list[str]]):
    return text