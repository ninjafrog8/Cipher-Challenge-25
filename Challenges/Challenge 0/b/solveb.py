
from Classes.FrequencyAnalysis.FrequencyAnalysis import *
from Classes.Substitution.substitution_decoder import *

from Classes.Caeser.caeser_decoder import *

text = read("b.txt")

cip = SubstitutionCIP(text)

cip.user_decode("cribs.txt", "alphabet.txt")