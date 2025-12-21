from Abstract.Properties.properties import ENGLISH_DIGRAPH_FREQUENCY, Properties
from Abstract.Properties.property_util import Property
from Abstract.Properties.property_util2 import ioc
from Abstract.samples import Samples
from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Current.toplaintext.datarep_10b import DataRep10b
from Util.Original.file_util import read_plain, read, write
from Util.Original.print_util import printd, pretty_print

from Abstract.DataRep.data_rep import DataRep
from Util.Original.text_util import get_alphabet, letter_as_alphabet_index, wrap_letter_from_index

from Current.toplaintext.class_10b import Challenge10b





c = Challenge10b("10b.txt")

c.testing7()

# DataRep10b(c)

# def to_letter(x):
#     if x in get_alphabet():
#         return x
#     return wrap_letter_from_index(int(x))
#
# t = [to_letter(x) for x in read("Current/10b.txt").replace(" ", "")]
#
# print(t)
#
# DataRep(t)