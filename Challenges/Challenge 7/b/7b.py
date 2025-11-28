from Tools.Substitution.substitution_decoder import *
from Tools.Ciphers import *
from Tools.Vigenere.vigenere_decoder import *
from Tools.Transposition.transposition_cipher_decoder import *

# possibilities
# vigenere
# trans + sub
# vigenere + trans
# sub


text = readftxt("7b")

#
# t = TranspositionDecoder(text)
#
# trans = t.from_key("231645")

# out = guess_key_from_crib(text, "MYDEAR")
#
# full = decode_vigenere(text, out)

pretty_print(text)



