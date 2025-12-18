from Abstract.Properties.properties import ioc
from Abstract.samples import Samples
from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Util.Original.file_util import read_plain, write

text = read_plain("Current/9a.txt")

def test():

    v = VigenereDecoder.default(text[::-1])

    out = v.solve_fully()

    write("Current/9a_decoded.txt", out)



print(ioc(Samples.VIGENERE_SAMPLE))

print(ioc(text))

test()