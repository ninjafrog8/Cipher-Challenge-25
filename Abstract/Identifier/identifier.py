from Abstract.FrequencyAnalysis.FrequencyAnalysis import letter_frequency_proportional, assess_frequency_distribution, \
    assess_frequency_distribution_text, digram_frequency_proportional, ordered_frequency_diff_flexible, \
    compare_frequencies
from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Util.common_util import *

from Abstract.Identifier.identifier_util import Property as cProperty, Assessment as cAssessment
class Util:
    @staticmethod
    def count_duplicates(text):
        t = text

        pairs = [(char, t[i + 1]) for i, char in enumerate(t) if i < len(t) - 1]
        return Util.count_duplicates_pairs(pairs)

    @staticmethod
    def count_duplicates_pairs(pairs):
        return [a == b for a, b in pairs].count(True)

class Identify:

    ENGLISH = read_plain("Abstract/Identifier/Samples/this_english.txt")
    PLAYFAIR_SAMPLE = read_plain("Abstract/Identifier/Samples/playfair.txt")
    VIGENERE_SAMPLE = read_plain("Abstract/Identifier/Samples/vigenere.txt")
    RANDOM_SAMPLE = read_plain("Abstract/Identifier/Samples/random_string.txt")

    ENGLISH_LETTER_FREQUENCY = letter_frequency_proportional(ENGLISH)
    def __init__(self, text : str):
        self.encrypted = to_plaintext(text)

    class Playfair:
        @staticmethod
        def get_digrams(text):
            pairs = []

            text = text[:len(text) - (len(text) % 2)]

            for i in range(0, len(text), 2):
                pairs.append(text[i:i+2])

            return pairs

        @staticmethod
        def digram_distribution_text(a, b):
            ad = Identify.Playfair.get_digrams(a)
            bd = Identify.Playfair.get_digrams(b)

            ap = digram_frequency_proportional(ad)
            bp = digram_frequency_proportional(bd)

            compared_frequencies = ordered_frequency_diff_flexible(ap, bp)

            dist = assess_frequency_distribution(compared_frequencies)

            return dist

        @staticmethod # todo maybe distribution should be against itself??? eg if everything is 0.01 or equally different then maybe this is the better metric to see how well digram structure has been preserved or if its random
        def digram_distribution(digrams):
            a = digram_frequency_proportional(digrams)
            b = digram_frequency_proportional(Identify.Playfair.get_digrams(Identify.ENGLISH))

            compared_frequencies = ordered_frequency_diff_flexible(a, b)


            return assess_frequency_distribution(compared_frequencies)


    def assess_vigenere(self, identifier = None):
        text = self.encrypted
        # pretty_print(text)
        if identifier is not None: print(identifier)

        get_factors = lambda l: [i for i in range(2, l) if l % i == 0]

        factors_property = cProperty("TEXT LENGTH FACTORS", lambda t: get_factors(len(t)))

        ic_property = cProperty("INDEX OF COINCIDENCE", lambda t : Util.count_duplicates(t) / len(t))

        v = VigenereDecoder(text, Identify.ENGLISH_LETTER_FREQUENCY, [])

        likeliest_key_length = cProperty("KEY LENGTH", lambda t : v.lowest_key_length(20))

        factors_property.display_print_outcome(text)
        ic_property.display_print_outcome(text)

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

        p = lambda t: Identify.Playfair.get_digrams(t)

        count_pairs_duplicates = cProperty("DIGRAM DUPLICATES", lambda t: Util.count_duplicates_pairs( p(t) ) )

        letter_freq_distribution = cProperty("LETTER FREQUENCY DISTRIBUTION", lambda t : assess_frequency_distribution_text(t, Identify.ENGLISH_LETTER_FREQUENCY))

        digram_frequency_distribution = cProperty("DIGRAM FREQUENCY DISTRIBUTION", lambda t : Identify.Playfair.digram_distribution(p(t)))

        playair = cAssessment("PLAYFAIR", {
            is_even : lambda x: x,
            count_general_duplicates : lambda x: True,
            count_pairs_duplicates : lambda x: x == 0,
            letter_freq_distribution : lambda x: x > 15,
            digram_frequency_distribution : lambda x: x < 30
        })

        playair.assess(text)

def test():
    playfair = Identify.PLAYFAIR_SAMPLE
    random_string = Identify.RANDOM_SAMPLE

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

