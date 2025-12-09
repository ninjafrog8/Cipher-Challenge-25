from Classes.Caeser.caeser_decoder import *
from Classes.FrequencyAnalysis.FrequencyAnalysis import *
from Classes.Ciphers import *

class TranspositionDecoder:


    def __init__(self, input):
        self.uncracked = input
        self.letters = input.replace(" ", "")

    def count_characters(self):
        return len(self.letters)

    def from_key(self, key : str, block_size : int = -1, alphabetical = True):
        width = len(key)

        col = self.as_columns(width)

        zipped = zip(col, [x for x in key])

        sorted_zip = sorted(zipped, key=lambda x: x[1], reverse=(not alphabetical))

        ordered_col = [col for col, key_letter in sorted_zip]

        return self.parse_from_columns(ordered_col, block_size)


    def as_columns(self, width : int):
        columns = [[] for _ in range(width)]

        for i, letter in enumerate(self.letters):
            columns[i % width].append(letter)

        return columns

    # assumes that all letters are used
    def parse_from_columns(self, columns : list[list[str]], make_blocks : int = -1):

        new = ""

        width = len(columns)

        for i in range(self.count_characters()):
            if make_blocks != -1 and i % make_blocks == 0 and i != 0: new += " "

            c = columns[i % width]

            new += c[min(i // width, len(c) - 1)]


        return new

def test():
    text = "HTEUQ IKCBO RWFNO JXUPM SVOET RHLEA YZDGO X"

    t = TranspositionDecoder(text)

    columns = t.as_columns(3)

    print(columns)

    print(t.parse_from_columns(columns, 5))

    print(t.from_key("BAD"))

