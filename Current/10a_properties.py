from Abstract.Properties.properties import ENGLISH_DIGRAPH_FREQUENCY, Properties
from Abstract.Properties.property_util import Property
from Abstract.samples import Samples
from Util.Original.file_util import read_plain
from Util.Original.print_util import printd

from Abstract.DataRep.data_rep import DataRep

get_factors = lambda l: [i for i in range(2, l) if l % i == 0]
text_length_factors = Property("TEXT LENGTH FACTORS", lambda t: get_factors(len(t)))

text = read_plain("Current/10a.txt")

print(len(text))
text_length_factors.display_print_outcome(text)

Properties.REPEATING_SUBSTRINGS.display_print_outcome(text)

Properties.REPEATING_SUBSTRINGS.display_print_outcome(Samples.RANDOM_SAMPLE[:len(text)])