from Tools.Substitution.substitution_decoder import *
from Tools.Ciphers import *
from Tools.Vigenere.vigenere_decoder import *

text = readftxt("7a")

out = decode_vigenere(text, "SENATOR")

print(out)

write("7a_decoded.txt", out)