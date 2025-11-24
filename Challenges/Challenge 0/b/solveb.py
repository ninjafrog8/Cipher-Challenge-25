
from Tools.FrequencyAnalysis.FrequencyAnalysis import *
from Tools.Substitution.substitutionCIP import *

from Tools.Caeser.caeserCIP import *

text = read("b.txt")

cip = SubstitutionCIP(text)

cip.user_decode("cribs.txt", "alphabet.txt")