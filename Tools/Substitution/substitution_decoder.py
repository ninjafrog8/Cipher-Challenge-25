from string import whitespace

from Tools.Caeser.caeser_decoder import *
from Tools.FrequencyAnalysis.FrequencyAnalysis import *
from Tools.Ciphers import *

def rev_dict(inpdict):
    return {v: k for k, v in inpdict.items()}
class SubstitutionAlphabetMap (AlphabetMap):

    # eg unmap THEq means jteq (returns JTEQ)
    def unmap_capitals(self, message : str):
        out = []

        reversed_dict = {v: k for k, v in self.dict.items()}

        for letter in message:
            if letter.islower() or letter not in list(reversed_dict.keys()):
                out.append(letter)

            else:
                out.append(reversed_dict[letter])

        unmap = "".join(out)
        return cf(unmap)

    def unmap(self, message : str):
        return self.unmap_capitals(cf(message))

class SubstitutionCIP:
    def __init__(self, input):
        self.uncracked = input

        self.cribs = {}

        self.alphabet_map = SubstitutionAlphabetMap()

        self.history = []
        self.history_cursor = -1

        self.current : list[str] = self.update_current()
        # self.update_history()

    def update_history(self):
        self.history_cursor += 1
        self.history.insert(self.history_cursor, self.alphabet_map.dict.copy())

    def rollback_history(self):
        if self.history_cursor == 0: Exception("No history to rollback to")

        self.history_cursor -= 1
        self.alphabet_map.dict = self.history[self.history_cursor]

        self.update_current()

    # uses frequency analysis to guess
    def add_crib_by_frequency(self, crib : str, ):
        d = possible_strings_by_frequency(self.uncracked, crib)
        likely = sort_items_by_frequency(d)[0][0]

        self.add_crib(likely, crib)

    def add_crib(self, uncracked_substring, crib, unsafe_values=False):
        self.cribs[uncracked_substring] = crib

        for a, b in zip(uncracked_substring, crib):
            self.alphabet_map.set_key(a, b, unsafe_values)

        self.update_current()

    def add_crib_from_current(self, current_substring, crib):
        unmap = self.alphabet_map.unmap(current_substring)
        self.add_crib(unmap, crib)

    def add_crib_unmap_capitals(self, current_substring, crib, unsafe_values=False):
        unmap = self.alphabet_map.unmap_capitals(current_substring)
        self.add_crib(unmap, crib, unsafe_values)

    def update_current(self):
        self.current = self.alphabet_map.map_for_display(self.uncracked)
        self.update_history()
        return self.current

    def get_output_plain(self):
        return self.alphabet_map.map(self.uncracked)

    def set_map(self, alphabet_map : AlphabetMap):
        self.alphabet_map = alphabet_map
        self.update_current()

    def sub_by_frequency(self, ):
        amap = frequency_analysis_map(self.uncracked)
        self.set_map(amap)
        return self.current

    def sub_letter_by_frequency(self, inp):
        letter = inp[0]

        amap = frequency_analysis_map(self.uncracked)

        rev = rev_dict(amap.dict)

        print(rev[letter], letter)
        self.add_crib(rev[letter], letter)

    def user_decode(self, cribs_file, alphabet_file, completed_text_file):
        inp = ""

        print("write 'exit' to exit")
        print("write 'save' to save the current alphabet to a file")
        print("format: {MATCH_UPPER} {CRIB}: ")
        print("write 'auto' instead of {MATCH} to use frequency analysis")
        print("write in UPPERCASE for letters that should be remapped from the current substitutions to the crib")
        print("write in lowercase for raw letters that should be remapped from the original code to the crib ")
        print("\nGREEN UPPER: letters that have been cracked/substituted. \nRED LOWER: unsubstituted, but other letters are currently substituted into this letter. \nWHITE LOWER: unsubstituted, uncracked. ")

        print()

        while inp != "exit":
            pretty_print(self.current, 150)
            inp = input("format: MATCH CRIB: ")

            if inp == "undo":
                self.rollback_history()

            elif inp == "freq_current":
                frequency_analysis_map(self.get_output_plain())

            elif inp == "save":
                # overwrite_dict(alphabet_file, self.alphabet_map.dict)
                writej(alphabet_file, self.alphabet_map.dict)
                write(completed_text_file, pretty_print_string(self.current))

            elif inp != "exit":
                a, b = inp.split(" ")
                sa, sb = a.strip(), b.strip()

                fa, fb = cf(sa), cf(sb)

                if a == "auto":
                    self.add_crib_by_frequency(fb)

                elif a == "freq":
                    self.sub_letter_by_frequency(fb)

                else:
                    if sb == "space":
                        self.add_crib_unmap_capitals(sa, ' ', unsafe_values=True)

                    else:
                        self.add_crib_unmap_capitals(sa, fb)

                overwrite_dict(cribs_file, self.cribs)



def substitution(challenge : str):
    text = read(f"{challenge}.txt")

    cip = SubstitutionCIP(text)

    cip.user_decode(f"{challenge}_cribs.txt", f"{challenge}_alphabet.json", f"{challenge}_decoded.txt")