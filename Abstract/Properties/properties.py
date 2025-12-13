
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

class Evaluations:
    DIGRAPH_FREQ = {
        "TH": 1.52,
        "HE": 1.28,
        "IN": 0.94,
        "ER": 0.94,
        "AN": 0.82,
        "RE": 0.68,
        "ND": 0.63,
        "AT": 0.59,
        "ON": 0.57,
        "NT": 0.56,
        "HA": 0.56,
        "ES": 0.56,
        "ST": 0.55,
        "EN": 0.55,
        "ED": 0.53,
        "TO": 0.52,
        "IT": 0.50,
        "OU": 0.50,
        "EA": 0.47,
        "HI": 0.46,
        "IS": 0.46,
        "OR": 0.43,
        "TI": 0.34,
        "AS": 0.33,
        "TE": 0.27,
        "ET": 0.19,
        "NG": 0.18,
        "OF": 0.16,
        "AL": 0.09,
        "DE": 0.09,
        "SE": 0.08,
        "LE": 0.08,
        "SA": 0.06,
        "SI": 0.05,
        "AR": 0.04,
        "VE": 0.04,
        "RA": 0.04,
        "LD": 0.02,
        "UR": 0.02
    }
    #t todo - really needs to be improved (probably also move scoring functions from other classes)
    @staticmethod
    def digraph_score(text, remove_char=""):  # this is a bit dumb (todo should be based on length)
        text = plaintext(text).replace(remove_char, "")

        score = 0

        for pair, frequency in list(Evaluations.DIGRAPH_FREQ.items()):
            count = text.count(pair)
            score += count * frequency

        return score

    DIGRAPH_SCORE = Property("DIGRAPH SCORE", digraph_score)
