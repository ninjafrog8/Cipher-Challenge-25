from Tools.Substitution.substitution_decoder import *
from Tools.Ciphers import *
from Tools.Vigenere.vigenere_decoder import *
from Tools.Transposition.transposition_cipher_decoder import *

challenge = "8a"

text = readftxt(challenge)

key = "CAROL"

out = decode_vigenere(text, key)

print(out)

write(f"{challenge}_decoded.txt", out)

