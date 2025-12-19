from Abstract.Identifier.identifier import Identify
from Abstract.samples import Samples
from Util.common_util import *



added = Identify(read_plain("Current/10b_added_groups.txt"))
multiplied = Identify(read_plain("Current/10b_multiplied_groups.txt"))
subtracted = Identify(read_plain("Current/10b_subtracted_groups.txt"))

control1 = Identify(Samples.PLAYFAIR_SAMPLE)
control2 = Identify(Samples.VIGENERE_SAMPLE)
control3 = Identify(Samples.RANDOM_SAMPLE)

for x, n in zip([added, subtracted, multiplied, control1, control2, control3], ["added", "subtracted", "multiplied", "playfair_sample", "vigenere_sample", "random_sample"]):
    # pretty_print(x.encrypted)
    print("\n\n", n)

    print("\nASSESS VIGENERE")
    x.assess_vigenere(n)

    print("\nASSESS PLAYFAIR")
    x.assess_playfair(n)


