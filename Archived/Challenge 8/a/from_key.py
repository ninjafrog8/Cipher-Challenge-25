from Abstract.Vigenere.vigenere_decoder import *

challenge = "8a"

text = readftxt(challenge)

key = "CAROL"

out = decode_vigenere(text, key)

print(out)

write(f"{challenge}_decoded.txt", out)

