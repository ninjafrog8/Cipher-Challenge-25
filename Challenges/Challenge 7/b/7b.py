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

# out = guess_key_from_crib(text, "MYDEAR")
#
# full = decode_vigenere(text, out)



print(dict_to_string(letter_spacing(text)))


print(dict_to_string(letter_spacing(last_text)))

pretty_print(text)

