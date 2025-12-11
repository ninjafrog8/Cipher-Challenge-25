from Abstract.Vigenere.vigenere_decoder import *

text = read("6b.txt").replace(" ", "")

pretty_print(text)

out = decode_vigenere(text, "NEWYORK")

pretty_print(out)

write("6b_decoded.txt", out)