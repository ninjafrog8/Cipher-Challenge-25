
import numpy as np

from Util.New.text_util import to_plaintext
from Util.Original.text_util import letter_as_alphabet_index, get_alphabet, plaintext


class HillCipher:

    @staticmethod
    def as_trigraphs_matrix(text):
        text = [[letter_as_alphabet_index(c) for c in text[i:i + 3]] for i in range(0, len(text), 3)]
        return text

    @staticmethod
    def np_trigraphs_to_text(inp):
        a = get_alphabet()

        print(inp)

        text = "".join(["".join([a[c] for c in x]) for x in inp])
        return text
    def __init__(self, encrypted):
        self.encrypted = plaintext(encrypted)
        self.trigraphs = HillCipher.as_trigraphs_matrix(self.encrypted)

    def decrypt(self, key):
        # print(self.trigraphs)

        dot = []
        for t in self.trigraphs:
            dot.append(np.dot(key, t))

        # print(dot)

        modded = [np.mod(d, 26) for d in dot]

        text = HillCipher.np_trigraphs_to_text(modded)
        return text

    def encrypt(self, key):
        # print(self.trigraphs)

        dot = []
        for t in self.trigraphs:
            dot.append(np.dot(key, t))

        # print(dot)

        modded =  [np.mod(d, 26) for d in dot]

        text = HillCipher.np_trigraphs_to_text(modded)
        return text