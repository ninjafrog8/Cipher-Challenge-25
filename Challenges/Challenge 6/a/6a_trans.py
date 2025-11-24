from Tools.Transposition.transposition_cipher_decoder import *
from Tools.Ciphers import *

text = read("a.txt")

trans = TranspositionDecoder(text)
out = trans.from_key("DOGE") # this was the actual key provided

print(out)
write("transposed.txt", out)

