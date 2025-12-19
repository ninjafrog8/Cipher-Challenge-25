from Abstract.Identifier.identifier import Identify
from Abstract.samples import Samples
from Util.common_util import *


ciphertext10a = read_plain("Current/10a.txt")

b = Identify(ciphertext10a)

control1 = Identify(Samples.PLAYFAIR_SAMPLE)
control2 = Identify(Samples.VIGENERE_SAMPLE)
control3 = Identify(Samples.RANDOM_SAMPLE)

for x, n in zip([b, control1, control2, control3], ["10a", "playfair_sample", "vigenere_sample", "random_sample"]):
    # pretty_print(x.encrypted)
    print("\n\n", n)

    print("\nASSESS VIGENERE")
    x.assess_vigenere(n)

    print("\nASSESS PLAYFAIR")
    x.assess_playfair(n)


