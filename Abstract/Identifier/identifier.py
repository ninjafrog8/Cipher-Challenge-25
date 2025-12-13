from Abstract.FrequencyAnalysis.FrequencyAnalysis import letter_frequency_proportional, assess_frequency_distribution, \
    assess_frequency_distribution_text, digram_frequency_proportional, ordered_frequency_diff_flexible, \
    compare_frequencies
from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Util.common_util import *

from Abstract.Identifier.identifier_util import Property as cProperty, Assessment as cAssessment
from Abstract.Identifier.identifier_util2 import *

from Abstract.Identifier.samples import Samples

from Abstract.Identifier.properties import *

class Identify:


    def __init__(self, text : str):
        self.encrypted = to_plaintext(text)


    def assess_vigenere(self, identifier = None):
        text = self.encrypted
        # pretty_print(text)
        if identifier is not None: print(identifier)

        get_factors = lambda l: [i for i in range(2, l) if l % i == 0]

        factors_property = cProperty("TEXT LENGTH FACTORS", lambda t: get_factors(len(t)))

        letters_in_row = cProperty("AVERAGE LETTERS IN ROW", lambda t : Util.count_duplicates(t) / len(t))

        v = VigenereDecoder(text, Samples.ENGLISH_LETTER_FREQUENCY, [])

        likeliest_key_length = cProperty("KEY LENGTH", lambda t : v.lowest_key_length(20))

        factors_property.display_print_outcome(text)
        letters_in_row.display_print_outcome(text)

        vigenere = cAssessment("VIGENERE", {
            likeliest_key_length : lambda x: x[0] < 15
        })

        vigenere.assess(text)

    def assess_playfair(self, identifier = None):

        text = self.encrypted
        # pretty_print(text)

        if identifier is not None: print(identifier)

        is_even = cProperty("IS EVEN", lambda t: len(t) % 2 == 0)

        count_general_duplicates = cProperty("LETTER DUPLICATES", lambda t : Util.count_duplicates(t))

        count_pairs_duplicates = Properties.COUNT_DIGRAM_DUPLICATES

        letter_freq_distribution = Properties.LETTER_FREQ_DISTRIBUTION

        digram_frequency_distribution = Properties.DIGRAM_FREQ_DISTRIBUTION

        playair = cAssessment("PLAYFAIR", {
            is_even : lambda x: x,
            count_general_duplicates : lambda x: True,
            count_pairs_duplicates : lambda x: x == 0,
            letter_freq_distribution : lambda x: x > 15,
            digram_frequency_distribution : lambda x: x < 30
        })

        playair.assess(text)

def test():
    playfair = Samples.PLAYFAIR_SAMPLE
    random_string = Samples.RANDOM_SAMPLE

    pretty_print(playfair)

    # pairs = Identify.Playfair.as_pairs(playfair)
    # print(pairs)

    p = Identify(playfair)
    p.assess_playfair()

# def test2():
#     ex = read_plain("Examples/8b.txt")
#
#     Identify.Playfair.digram_distribution_text(ex, Identify.ENGLISH)


# test()
# test2()

