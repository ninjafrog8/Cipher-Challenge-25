from Abstract.Vigenere.vigenere_decoder import *

text = readftxt("7a")

out = decode_vigenere(text, "SENATOR")

print(out)

write("7a_decoded.txt", out)