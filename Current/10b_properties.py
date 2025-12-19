from Abstract.Properties.properties import ENGLISH_DIGRAPH_FREQUENCY, Properties
from Abstract.Properties.property_util import Property
from Abstract.samples import Samples
from Util.Original.file_util import read_plain, read
from Util.Original.print_util import printd

from Abstract.DataRep.data_rep import DataRep
from Util.Original.text_util import get_alphabet, letter_as_alphabet_index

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

def manipulate_letters(f):
    global groups
    groups = [[a, f(b)] for a, b in groups]

manipulate_letters(lambda x: [letter_as_alphabet_index(y) for y in x])

print(groups)
