from Classes.Substitution.substitution_decoder import *
from Classes.Ciphers import *
from Classes.Vigenere.vigenere_decoder import *
from Classes.Transposition.transposition_cipher_decoder import *

challenge = "8a"

text = readftxt(challenge)

key = "CAROL"

out = decode_vigenere(text, key)

print(out)

write(f"{challenge}_decoded.txt", out)

