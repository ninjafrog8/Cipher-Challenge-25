
from Abstract.FrequencyAnalysis.FrequencyAnalysis import *
from Abstract.Substitution.substitution_decoder import *

from Abstract.Caeser.caeser_decoder import *

text = read("b.txt")

cip = SubstitutionCIP(text)

cip.user_decode("cribs.txt", "alphabet.txt")