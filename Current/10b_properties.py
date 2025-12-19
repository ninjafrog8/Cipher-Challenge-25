from Abstract.Properties.properties import ENGLISH_DIGRAPH_FREQUENCY, Properties
from Abstract.Properties.property_util import Property
from Abstract.samples import Samples
from Util.Original.file_util import read_plain
from Util.Original.print_util import printd

from Abstract.DataRep.data_rep import DataRep


text = read_plain("Current/10b.txt")
