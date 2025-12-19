from Abstract.Properties.properties import ENGLISH_DIGRAPH_FREQUENCY, Properties
from Abstract.samples import Samples
from Util.Original.file_util import read_plain
from Util.Original.print_util import printd

from Abstract.DataRep.data_rep import DataRep

text = read_plain("Current/10b.txt")

added = read_plain("Current/10b_added_groups.txt")
multiplied = read_plain("Current/10b_multiplied_groups.txt")
subtracted = read_plain("Current/10b_subtracted_groups.txt")

rep = DataRep(multiplied)


