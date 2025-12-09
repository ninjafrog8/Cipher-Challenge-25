
from Classes.Caeser.caeser_decoder import *
from Classes.FrequencyAnalysis.FrequencyAnalysis import *

text = read("a.txt")

# key = 13
#
# print(decrypt(text, key))



print(decrypt_via_frequency_analysis(text))