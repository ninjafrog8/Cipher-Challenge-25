from Abstract.Properties.properties import ENGLISH_DIGRAPH_FREQUENCY, Properties
from Abstract.Properties.property_util import Property
from Abstract.Properties.property_util2 import ioc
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

def manipulate_letter_group(f, g):
    return [[a, f(b)] for a, b in g]

def return_letter_groups(f, g):
    return [f(b) for a, b in g]

def perform_on_letters(f, g):
    var = [[f(y) for y in b] for a, b in g]

def perform_on_numbers(f, g):
    var = [f(a) for a, b in g]

letters_contained = set()
perform_on_letters(lambda x: letters_contained.add(x), groups)
letters_contained = sorted(list(letters_contained))

print(letters_contained)

groups_numbers = manipulate_letter_group(lambda x: [letter_as_alphabet_index(y) for y in x], groups)

numbers_contained : set = set()
perform_on_numbers(lambda x: numbers_contained.add(int(x)), groups_numbers)

print(numbers_contained)
print(len(numbers_contained))

groups_index = manipulate_letter_group(lambda g: [[letter_as_alphabet_index(p) for p in letters_contained].index(x) for x in g], groups_numbers)
print(groups_index)

print("\n")

# todo repeats within the lists

# todo relationship between number and group/group length
# print(manipulate_letter_group(lambda x: len(x), groups))

print(manipulate_letter_group(lambda x: len(x), groups_index))

only_seven = ["".join(b) for a, b in groups if a == 5]
print(only_seven)

print(ioc("".join(only_seven)))