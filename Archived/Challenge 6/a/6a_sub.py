from Abstract.Substitution.substitution_decoder import *
from Util.common_util import *

text = read("6a_trans.txt")

sub = SubstitutionCIP(text)

# pretty_print(sub.sub_by_frequency())

substitution("6a_trans")

