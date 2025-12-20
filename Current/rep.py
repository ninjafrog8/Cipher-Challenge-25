from Abstract.Properties.properties import ENGLISH_DIGRAPH_FREQUENCY, Properties
from Abstract.samples import Samples
from Util.Original.file_util import read_plain, read
from Util.Original.print_util import printd

from Abstract.DataRep.data_rep import DataRep
from Util.Original.text_util import get_alphabet

text = read_plain("Current/10b.txt")

text_full = read("Current/10b.txt").replace(" ", "")

# added = read_plain("Current/10b_added_groups.txt")
# multiplied = read_plain("Current/10b_multiplied_groups.txt")
# subtracted = read_plain("Current/10b_subtracted_groups.txt")

s = set()
pairs = [text_full[i:i+2] for i in range(0, len(text), 2)]

[s.add(x) for x in pairs]

unique_pairs = sorted(s)

print(sorted(s))

print(len(s))

character_map = get_alphabet() + [x.lower() for x in get_alphabet()]

to_text = "".join([character_map[unique_pairs.index(x)] for i, x in enumerate(pairs)])

print(to_text)

rep = DataRep(to_text.upper())


