from Tools.Substitution.substitution_decoder import *
from Tools.Ciphers import *
from Tools.Vigenere.vigenere_decoder import *
from Tools.Transposition.transposition_cipher_decoder import *

# possibilities
# vigenere
# transposition + substitution
# vigenere + transposition
# substitution



text = readftxt("7b")

last_text = readftxt("7a")


def guessing_key():
    out = guess_key_from_crib(text, "MYDEAR")

    full = decode_vigenere(text, out)


def print_spacing():
    print(dict_to_string(letter_spacing(text)))
    print(dict_to_string(letter_spacing(last_text)))

predicted_frequency = readj("7a_decoded_letter_frequency.json")

printd(compare_frequency_text(text, predicted_frequency))

# printd(compare_frequencies(predicted_frequency, expected_frequency()))

# pretty_print(text)

