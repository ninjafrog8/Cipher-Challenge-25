from Tools.Substitution.substitution_decoder import *
from Tools.Ciphers import *
from Tools.Vigenere.vigenere_decoder import *
from Tools.Transposition.transposition_cipher_decoder import *
from Tools.Playfair.playfair_cipher import *

text = readftxt("8b", False)
text_stripped = readftxt("8b", True)

predicted_frequency = readj("7a_decoded_letter_frequency.json")

for word in