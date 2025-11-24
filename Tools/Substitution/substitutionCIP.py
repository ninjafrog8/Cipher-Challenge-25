from string import whitespace

from Tools.Caeser.caeserCIP import *
from Tools.FrequencyAnalysis.FrequencyAnalysis import *
from Tools.Ciphers import *

class SubstitutionAlphabetMap (AlphabetMap):
    def unmap(self, message : str):
        out = []

        reversed_dict = {v: k for k, v in self.dict.items()}

        for letter in message:
            if letter not in list(reversed_dict.keys()):
                out.append(letter)

            else:
                out.append(reversed_dict[letter])

        unmap = "".join(out)
        print(unmap)
        return unmap

class SubstitutionCIP:
    def __init__(self, input):
        self.uncracked = input

        self.current = input

        self.cribs = {}

        self.alphabet_map = SubstitutionAlphabetMap()

    # uses frequency analysis to guess
    def add_crib_by_frequency(self, crib : str, ):
        d = possible_strings_by_frequency(self.uncracked, crib)
        likely = items_by_frequency(d)[0][0]

        self.add_crib(likely, crib)

    def add_crib(self, uncracked_substring, crib):
        self.cribs[uncracked_substring] = crib

        for a, b in zip(uncracked_substring, crib):
            self.alphabet_map.set_key(a, b)

        self.get_current()

    def add_crib_from_current(self, current_substring, crib):
        unmap = self.alphabet_map.unmap(current_substring)

        self.add_crib(unmap, crib)


    def get_current(self):
        self.current = self.alphabet_map.map_for_display(self.uncracked)
        return self.current

    def user_decode(self, cribs_file):
        inp = ""

        print("write 'exit' to exit")
        print("format: {MATCH} {CRIB}: ")
        print("write 'auto' instead of {MATCH} to use frequency analysis")

        while inp != "exit":
            pretty_print(self.current)
            inp = input("format: MATCH CRIB: ")

            a, b = inp.split(" ")
            fa, fb = format_text(a).strip(), format_text(b).strip()

            if a == "auto":
                self.add_crib_by_frequency(fb)

            else:
                self.add_crib_from_current(fa, fb)

            overwrite_dict(cribs_file, self.cribs)

