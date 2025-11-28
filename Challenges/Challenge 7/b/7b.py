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

last_text_decoded = readftxt("7a_decoded")


def guessing_key():
    out = guess_key_from_crib(text, "MYDEAR")

    full = decode_vigenere(text, out)


def print_spacing():
    print(dict_to_string(letter_spacing(text)))
    print(dict_to_string(letter_spacing(last_text)))

def testing_frequency():

    predicted_frequency = readj("7a_decoded_letter_frequency.json")

    analysis = compare_frequency_text(last_text_decoded, predicted_frequency)


    # printd(compare_frequencies(predicted_frequency, expected_frequency()))

    printd(analysis)

    print(assess_frequency(analysis))


    # pretty_print(text)

EXPECTED_WORDS = [
    "PRESIDENT",
    "OFFICE",
    "THADDEUS",
    "TENURE",
    "HOUSE",
]
def hits():
    print (search_for_hits(text, EXPECTED_WORDS))

print(text_as_diffs(text))

pretty_print(text)