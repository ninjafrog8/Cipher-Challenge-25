
from Tools.Caeser.caeserCIP import *
from Tools.FrequencyAnalysis.FrequencyAnalysis import *

text = read("a.txt")

# key = 13
#
# print(decrypt(text, key))



print(decrypt_via_frequency_analysis(text))