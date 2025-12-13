from Classes.Vigenere.vigenere_decoder import VigenereDecoder

from Abstract.Properties.property_util import Property as Property, Assessment as Assessment

from Abstract.Properties.properties import *

class Identify:


    def __init__(self, text : str):
        self.encrypted = to_plaintext(text)


    def assess_vigenere(self, identifier = None):
        text = self.encrypted
        # pretty_print(text)
        if identifier is not None: print(identifier)

        get_factors = lambda l: [i for i in range(2, l) if l % i == 0]

        text_length_factors = Property("TEXT LENGTH FACTORS", lambda t: get_factors(len(t)))
        factors_property = text_length_factors


        letters_in_row = Properties.DUPLICATE_LETTER_AVERAGE

        # v = VigenereDecoder(text, Samples.ENGLISH_LETTER_FREQUENCY, [])


        likeliest_key_length = Properties.VIGENERE_KEY_LENGTH

        factors_property.display_print_outcome(text)
        letters_in_row.display_print_outcome(text)

        vigenere = Assessment("VIGENERE", {
            likeliest_key_length : lambda x: x[0] < 15
        })

        count, total = vigenere.assess(text)
        return count

    def assess_playfair(self, identifier = None):

        text = self.encrypted
        # pretty_print(text)

        if identifier is not None: print(identifier)

        is_even = Property("IS EVEN", lambda t: len(t) % 2 == 0)

        count_general_duplicates = Property("LETTER DUPLICATES", lambda t : Util.count_duplicates(t))

        count_pairs_duplicates = Properties.COUNT_DIGRAM_DUPLICATES

        letter_freq_distribution = Properties.LETTER_FREQ_DISTRIBUTION

        digram_frequency_distribution = Properties.DIGRAM_FREQ_DISTRIBUTION

        playair = Assessment("PLAYFAIR", {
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

