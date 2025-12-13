from Abstract.Identifier.identifier import Identify
from Abstract.Identifier.samples import Samples
from Util.common_util import *

ciphertext9a = read_plain("Current/9a.txt")
ciphertext9b = read_plain("Current/9b.txt")

a = Identify(ciphertext9a)
b = Identify(ciphertext9b)

control1 = Identify(Samples.PLAYFAIR_SAMPLE)
control2 = Identify(Samples.VIGENERE_SAMPLE)
control3 = Identify(Samples.RANDOM_SAMPLE)

for x, n in zip([b, control1, control2, control3], ["9b", "playfair_sample", "vigenere_sample", "random_sample"]):
    pretty_print(x.encrypted)

    print("ASSESS VIGENERE")
    x.assess_vigenere(n)

    print("ASSESS PLAYFAIR")
    x.assess_playfair(n)


