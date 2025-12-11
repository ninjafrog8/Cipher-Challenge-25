from Util.common_util import *


class Identify:

    def __init__(self, text : str):
        self.encrypted = to_plaintext(text)

        self.playfair_sample = read_plain(text)
        self.vigenere_sample = read_plain(text)

    class Playfair:
        @staticmethod
        def as_pairs(text):
            pairs = []
            for i in range(0, len(text), 2):
                pairs.append(text[i:i+2])

            return pairs


    def playfair(self):
        pass



