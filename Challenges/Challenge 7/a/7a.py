from Classes.Substitution.substitution_decoder import *
from Classes.Ciphers import *
from Classes.Vigenere.vigenere_decoder import *

text = readftxt("7a")

out = decode_vigenere(text, "SENATOR")

print(out)

write("7a_decoded.txt", out)