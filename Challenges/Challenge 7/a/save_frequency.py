from Classes.Ciphers import *
from Classes.FrequencyAnalysis.FrequencyAnalysis import *

name = input("textfile name (without extension): ")

file = readftxt(name)

d = letter_frequency_proportional(file)

writej(f"{name}_letter_frequency.json", d)
