from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Util.Original.file_util import read_plain
from Util.Original.print_util import pretty_print

text = read_plain("Current/10a.txt")

pretty_print(text)

v = VigenereDecoder.default(text)

# pretty_print(v.solve_at_key_length(13))

# DEFGHIJK
pretty_print(v.key_transform("DEFGHIJKLMNOPDEFGHIJKLMNOP"))