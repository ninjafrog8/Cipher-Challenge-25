from Classes.Substitution.substitution_decoder import *
from Classes.Ciphers import *
from Classes.Vigenere.vigenere_decoder import *
from Classes.Transposition.transposition_cipher_decoder import *

text = readftxt("8a")

predicted_frequency = readj("7a_decoded_letter_frequency.json")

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

v = VigenereDecoder(text, predicted_frequency, extra_words)

v.solve_fully()



