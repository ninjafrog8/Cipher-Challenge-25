from Abstract.Identifier.identifier import Identify
from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Util.Original.file_util import read_plain, write, readj

text = read_plain("Current/9a.txt")

v = VigenereDecoder.default(text)

out = v.solve_fully()

write("Current/9a_decoded.txt", out)