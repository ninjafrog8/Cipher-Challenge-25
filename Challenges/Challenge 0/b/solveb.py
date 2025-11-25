
from Tools.FrequencyAnalysis.FrequencyAnalysis import *
from Tools.Substitution.substitution_decoder import *

from Tools.Caeser.caeser_decoder import *

text = read("b.txt")

cip = SubstitutionCIP(text)

cip.user_decode("cribs.txt", "alphabet.txt")