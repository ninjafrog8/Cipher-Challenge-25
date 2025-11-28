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

last_text = readftxt("7a")

freq = frequency_analysis_map(text)

freqa = frequency_analysis_map(last_text)




# out = guess_key_from_crib(text, "MYDEAR")
#
# full = decode_vigenere(text, out)

print(single_letter_spacing(text, "V"))

pretty_print(text)



