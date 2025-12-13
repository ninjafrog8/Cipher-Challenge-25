
from Abstract.Identifier.identifier_util import *
from Abstract.Identifier.samples import Samples
from Abstract.Identifier.identifier_util2 import *

def ioc(text): # 1.7
    freq = letter_frequency(text)

    run = 0
    for l in get_alphabet():
        run += freq[l] * (freq[l] - 1)

    close = (run * 26) / (len(text) * (len(text) - 1))
    return close


class Properties:
    COUNT_DIGRAM_DUPLICATES = Property("DIGRAM DUPLICATES", lambda t: Util.count_duplicates_pairs( Playfair.get_digrams(t) ) )
    LETTER_FREQ_DISTRIBUTION = Property("LETTER FREQUENCY DISTRIBUTION", lambda t : assess_frequency_distribution_text(t, Samples.ENGLISH_LETTER_FREQUENCY))
    DIGRAM_FREQ_DISTRIBUTION = Property("DIGRAM FREQUENCY DISTRIBUTION", lambda t : Playfair.digram_distribution(Playfair.get_digrams(t)))

    IOC = Property("INDEX OF COINCIDENCE", ioc)