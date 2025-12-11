from Abstract.Transposition.transposition_cipher_decoder import *
from Util.common_util import *

text = read("a.txt")

trans = TranspositionDecoder(text)
out = trans.from_key("DOGE") # this was the actual key provided

print(out)
write("6a_trans.txt", out)

