from Util.common_util import *


class Identify:

    def __init__(self, text : str):
        self.encrypted = to_plaintext(text)

        self.playfair_sample = read_plain(text)
        self.vigenere_sample = read_plain(text)

    def playfair(self):
        pass



