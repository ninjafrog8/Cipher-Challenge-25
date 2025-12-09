from Classes.Substitution.substitution_decoder import *
from Classes.Ciphers import *

text = read("6a_trans.txt")

sub = SubstitutionCIP(text)

# pretty_print(sub.sub_by_frequency())

substitution("6a_trans")

