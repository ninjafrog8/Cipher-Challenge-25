from Classes.Substitution.substitution_decoder import *
from Classes.Ciphers import *
from Classes.Vigenere.vigenere_decoder import *
from Classes.Transposition.transposition_cipher_decoder import *

# possibilities
# vigenere
# transposition + substitution
# vigenere + transposition
# substitution



text = readftxt("7b")

last_text = readftxt("7a")

last_text_decoded = readftxt("7a_decoded")

predicted_frequency = readj("7a_decoded_letter_frequency.json")

def guessing_key():
    out = guess_key_from_crib(text, "MYDEAR")

    full = decode_vigenere(text, out)


def print_spacing():
    print(dict_to_string(letter_spacing(text)))
    print(dict_to_string(letter_spacing(last_text)))

def testing_frequency():


    analysis = compare_frequency_text(text, predicted_frequency)

    # printd(compare_frequencies(predicted_frequency, expected_frequency()))

    printd(analysis)

    # print(assess_frequency(analysis))

    printd(letter_frequency_proportional(text))
    printd(predicted_frequency)

    print(assess_frequency_distribution(analysis))

    pretty_print(text)

EXPECTED_WORDS = [
    "PRESIDENT",
    "OFFICE",
    "THADDEUS",
    "TENURE",
    "HOUSE",
]
def hits():
    print (search_for_hits(text, EXPECTED_WORDS))

def decode():
    decoder = VigenereDecoder(text, predicted_frequency, EXPECTED_WORDS)

    def search_for_keys():

        decoder.try_key_length(6) # had lowest frequency distribution, so was used

        print(decoder.uncracked_diffs)
        decoder.solve_at_key_length(6)

    def use_found_key():
        t = decoder.key_transform("FRIEND")

        print(t)
        write("7b_decoded.txt", t)

    use_found_key()

decode()

