from Abstract.Properties.properties import ENGLISH_DIGRAPH_FREQUENCY, Properties
from Abstract.Properties.property_util import Property
from Abstract.Properties.property_util2 import ioc
from Abstract.samples import Samples
from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Util.Original.file_util import read_plain, read, write
from Util.Original.print_util import printd, pretty_print

from Abstract.DataRep.data_rep import DataRep
from Util.Original.text_util import get_alphabet, letter_as_alphabet_index, wrap_letter_from_index

def manipulate_letter_group(f, g):
    return [[a, f(b)] for a, b in g]

def return_letter_groups(f, g):
    return [f(b) for a, b in g]

def perform_on_letters(f, g):
    var = [[f(y) for y in b] for a, b in g]

def perform_on_numbers(f, g):
    var = [f(a) for a, b in g]
class Challenge10b:
    def __init__(s, file):
        s.text_full = read(f"Current/{file}")
        s.text = read_plain(f"Current/{file}")

        s.groups = []
        s.groups_numbers = []
        s.get_groups()

        # LETTER SET
        s.letters_contained = set()
        perform_on_letters(lambda x: s.letters_contained.add(x), s.groups)
        s.letters_contained = sorted(list(s.letters_contained))

        # NUMBER SET
        s.numbers_contained: set = set()
        perform_on_numbers(lambda x: s.numbers_contained.add(int(x)), s.groups_numbers)

        # MORE GROUPS
        s.groups_index = manipulate_letter_group(
            lambda g: [[letter_as_alphabet_index(p) for p in s.letters_contained].index(x) for x in g], s.groups_numbers)

        s.to_display()
        s.testing()
    def get_groups(s):
        current = []
        for l in s.text_full:
            if l in [str(x) for x in range(10)]:
                s.groups.append(current)
                current = [int(l), ""]

            elif l in get_alphabet():
                current[1] += l

        s.groups = s.groups[1:]

        s.groups_numbers = manipulate_letter_group(lambda x: [letter_as_alphabet_index(y) for y in x], s.groups)

    def to_display(s):

        print(s.letters_contained)


        print(s.numbers_contained)
        print(len(s.numbers_contained))

        print(s.groups_index)

        print("\n")

    def testing(s):

        # todo repeats within the lists

        # todo relationship between number and group/group length
        # print(manipulate_letter_group(lambda x: len(x), groups))

        print(manipulate_letter_group(lambda x: len(x), s.groups_index))

        only_seven = ["".join(b) for a, b in s.groups if a == 5]
        print(only_seven)

        print(ioc("".join(only_seven)))


class DataRep10b (DataRep):

    def create_layout(self):
        pass




Challenge10b("10b.txt")