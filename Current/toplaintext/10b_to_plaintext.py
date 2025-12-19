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



letters_contained : set = set()
perform_on_letters(lambda x: letters_contained.add(x))

manipulate_letter_group(lambda x: [letter_as_alphabet_index(y) for y in x])


print(letters_contained)

print(len(letters_contained))

print(groups)

added = "".join(["".join([wrap_letter_from_index(x + a) for x in b]) for a, b in groups])
subtracted = "".join(["".join([wrap_letter_from_index(x - a) for x in b]) for a, b in groups])
multiplied = "".join(["".join([wrap_letter_from_index(x * (a + 1)) for x in b]) for a, b in groups])

letter_sum = "".join([wrap_letter_from_index(sum(b) + a) for a, b in groups])
letter_mult = "".join([wrap_letter_from_index(sum(b) * a) for a, b in groups])

current_test = letter_mult

# rep = DataRep(current_test)

pretty_print(current_test)

pretty_print(current_test, blocks=5)

# write("Current/10b_added_groups.txt", added)
# write("Current/10b_subtracted_groups.txt", subtracted)
# write("Current/10b_multiplied_groups.txt", multiplied)

# print(Properties.COUNT_DIGRAM_DUPLICATES.calculate(current_test))
#
# print(Properties.VIGENERE_KEY_LENGTH.calculate(subtracted))



# print(Properties.REPEATING_SUBSTRINGS.calculate(subtracted))
#
# print(Properties.REPEATING_SUBSTRINGS.calculate(added))

# get_factors = lambda l: [i for i in range(2, l) if l % i == 0]
# text_length_factors = Property("TEXT LENGTH FACTORS", lambda t: get_factors(len(t)))
# text_length_factors.display_print_outcome(added)

#
# print(Properties.REPEATING_SUBSTRINGS.calculate(current_test))
#
# print(Properties.REPEATING_SUBSTRINGS.calculate(Samples.RANDOM_SAMPLE[:len(current_test)]))

# v = VigenereDecoder.default(current_test[::-1])
#
# v.solve_at_key_length(13)