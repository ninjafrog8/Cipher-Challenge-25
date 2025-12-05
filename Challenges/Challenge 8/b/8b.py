from Tools.Substitution.substitution_decoder import *
from Tools.Ciphers import *
from Tools.Vigenere.vigenere_decoder import *
from Tools.Transposition.transposition_cipher_decoder import *
from Tools.Playfair.playfair_cipher import *

text = readftxt("8b", False)
text_stripped = readftxt("8b", True)

predicted_frequency = readj("7a_decoded_letter_frequency.json")

pretty_print(text)

def testing():

    c = compare_frequencies(letter_frequency_proportional(text_stripped), predicted_frequency, )

    printd(c)

    print(assess_frequency_distribution(c))

def testing2():

    pretty_print(plaintext(playfair_decrypt(text, "BABBAGE")))

k = key_as_matrix("")

print_rectangle(k)

crack(text, k)