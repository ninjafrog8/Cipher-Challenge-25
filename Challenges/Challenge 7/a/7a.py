from Tools.Substitution.substitution_decoder import *
from Tools.Ciphers import *
from Tools.Vigenere.vigenere_decoder import *

text = read("7a.txt").replace(" ", "")

# out = guess_key_from_crib(text, "SENATOR")

out = decode_vigenere(text, "SENATOR")

print(out)

write("7a_decoded.txt", out)