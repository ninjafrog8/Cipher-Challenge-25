from Abstract.Properties.properties import ENGLISH_DIGRAPH_FREQUENCY, Properties
from Abstract.Properties.property_util import Property
from Abstract.samples import Samples
from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Util.Original.file_util import read_plain, read, write
from Util.Original.print_util import printd, pretty_print

from Abstract.DataRep.data_rep import DataRep
from Util.Original.text_util import get_alphabet, letter_as_alphabet_index, wrap_letter_from_index

text_full = read("Current/10b.txt")
text = read_plain("Current/10b.txt")

groups = []

current = []
for l in text_full:
    if l in [str(x) for x in range(10)]:
        groups.append(current)
        current = [int(l), ""]

    elif l in get_alphabet():
        current[1] += l

groups = groups[1:]

def manipulate_letter_group(f):
    global groups
    groups = [[a, f(b)] for a, b in groups]

def perform_on_letters(f):
    var = [[f(y) for y in b] for a, b in groups]


def perform_on_numbers(f):
    var = [f(a) for a, b in groups]

letters_contained : set = set()
perform_on_letters(lambda x: letters_contained.add(x))

manipulate_letter_group(lambda x: [letter_as_alphabet_index(y) for y in x])

numbers_contained : set = set()
perform_on_numbers(lambda x: numbers_contained.add(int(x)))

print(numbers_contained)
print(len(numbers_contained))

manipulate_letter_group(lambda g: [[letter_as_alphabet_index(p) for p in list(letters_contained)].index(x) for x in g])


print(groups)

