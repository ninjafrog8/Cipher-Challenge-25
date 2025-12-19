from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Util.Original.file_util import read_plain, write
from Util.Original.print_util import pretty_print

text = read_plain("Current/10a.txt")

weird = read_plain("Current/10a_weird_bits.txt")

pretty_print(text, size = 100, blocks=13)

v = VigenereDecoder.default(text)

# pretty_print(v.solve_at_key_length(13))

# DEFGHIJK
pretty_print(v.key_transform("DEFGHIJKLMNOP_QRZZZZZZZZZZZ"), size = 100, blocks=13)

# unsolved = "".join([text[i+13:i+26] for i in range(0, len(text), 26)])

# write("Current/10a_weird_bits.txt", unsolved)