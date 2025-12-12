from Abstract.Identifier.identifier import Identify
from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Util.Original.file_util import read_plain, write, readj

text = read_plain("Current/9a.txt")

# todo make this a default value
extra_words = readj("Abstract/extra_words.json")
v = VigenereDecoder(text, Identify.ENGLISH_LETTER_FREQUENCY, extra_words)

out = v.solve_fully()

write("Current/9a_decoded.txt", out)