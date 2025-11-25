from Tools.Substitution.substitution_decoder import *
from Tools.Ciphers import *
from Tools.Caeser.caeser_decoder import *

from colorama import Fore

text = read("6b.txt").replace(" ", "")

text_str = [x for x in pretty_print_string(text).split("\n") if x != ""]

alphabet = ""
for i, _ in enumerate(text):
    char = wrap_letter_from_index(i)
    alphabet += str(i % 10)

alphabet_split = [x for x in pretty_print_string(alphabet).split("\n") if x != ""]

out = []
wyi

newyork

for line, alpha in zip(text_str, alphabet_split):
    print(line)
    print(wrap_in_color(alpha, Fore.RED))

