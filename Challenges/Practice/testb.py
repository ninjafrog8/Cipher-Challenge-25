from Tools.Substitution.substitution_decoder import *
from Tools.Ciphers import *

text = read("1b.txt")

sub = SubstitutionCIP(text)

pretty_print(sub.sub_by_frequency())
