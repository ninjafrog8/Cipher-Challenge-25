
from Abstract.Properties.property_util import *
from Abstract.Properties.property_util2 import *
from Abstract.samples import Samples
from Classes.Vigenere.vigenere_decoder import VigenereDecoder


ENGLISH_LETTER_FREQUENCY = letter_frequency_proportional(Samples.ENGLISH)
ENGLISH_DIGRAPH_FREQUENCY = digram_frequency_proportional(Digrams.get_digrams(Samples.ENGLISH))

class Properties:
    LETTER_FREQUENCY = Property("LETTER FREQUENCY", letter_frequency_proportional)
    DIGRAM_FREQUENCY = Property("DIGRAM FREQUENCY", lambda x: digram_frequency_proportional(Digrams.get_digrams(x)))

    COUNT_DIGRAM_DUPLICATES = Property("DIGRAM DUPLICATES", lambda t: Util.count_duplicates_pairs(Digrams.get_digrams(t)))
    LETTER_FREQ_DISTRIBUTION = Property("LETTER FREQUENCY DISTRIBUTION", lambda t : assess_frequency_distribution_text(t, ENGLISH_LETTER_FREQUENCY))

    DIGRAM_FREQ_DISTRIBUTION = Property("DIGRAM FREQUENCY DISTRIBUTION", lambda t: Digrams.digram_distribution_text(t, Samples.ENGLISH))

    IOC = Property("INDEX OF COINCIDENCE", ioc)

    DUPLICATE_LETTER_AVERAGE = Property("AVERAGE LETTERS DUPLICATES (not digraph duplicates)", lambda t: Util.count_duplicates(t) / len(t))

    VIGENERE_KEY_LENGTH = Property("KEY LENGTH", lambda t: VigenereDecoder.default(t).lowest_key_length(200))

    REPEATING_SUBSTRINGS = Property("REPEATING SUBSTRINGS", lambda t: repeating_substrings_occurrences(t))

    REPEATING_SUBSTRINGS_MAX = Property("REPEATING SUBSTRINGS", lambda t: repeating_substrings_occurrences(t, max_length=len(t)))