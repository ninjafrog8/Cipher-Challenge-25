from Abstract.Properties.properties import ENGLISH_DIGRAPH_FREQUENCY, Properties
from Abstract.samples import Samples
from Util.Original.print_util import printd

from Abstract.DataRep.data_rep import DataRep

sample = Samples.PLAYFAIR_SAMPLE

rep = DataRep(sample)

rep.substitution_plot()