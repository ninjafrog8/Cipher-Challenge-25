
from Abstract.Properties.property_util import *
from Abstract.Properties.property_util2 import *
from Classes.Vigenere.vigenere_decoder import VigenereDecoder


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

    DUPLICATE_LETTER_AVERAGE = Property("AVERAGE LETTERS DUPLICATES (not digraph duplicates)", lambda t: Util.count_duplicates(t) / len(t))

    VIGENERE_KEY_LENGTH = Property("KEY LENGTH", lambda t: VigenereDecoder.default(t).lowest_key_length(20))

