from Util.common_util import *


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

    ENGLISH = read_plain("Samples/this_english.txt")
    PLAYFAIR_SAMPLE = read_plain("Samples/playfair.txt")
    VIGENERE_SAMPLE = read_plain("Samples/vigenere.txt")
    RANDOM_SAMPLE = read_plain("Samples/random_string.txt")
    def __init__(self, text : str):
        self.encrypted = to_plaintext(text)


    class Playfair:
        @staticmethod
        def as_pairs(text):
            pairs = []
            for i in range(0, len(text), 2):
                pairs.append(text[i:i+2])

            return pairs




    def assess_playfair(self):
        t = self.encrypted

        is_even = len(t) % 2 == 0

        count_general_duplicates =  Util.count_duplicates(t)

        count_pairs_duplicates = Util.count_duplicates_pairs(Identify.Playfair.as_pairs(t))



def test():
    playfair = Identify.PLAYFAIR_SAMPLE
    random_string = Identify.RANDOM_SAMPLE

    pretty_print(playfair)

    # pairs = Identify.Playfair.as_pairs(playfair)
    # print(pairs)

    p = Identify(playfair)
    p.assess_playfair()

test()


