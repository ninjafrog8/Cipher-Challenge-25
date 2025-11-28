from Tools.Ciphers import *
from Tools.FrequencyAnalysis.FrequencyAnalysis import *

VIGENERE_LOOKUP = [
    [wrap_letter_from_index(i + j) for i in range(alphabet_length())] for j in range(alphabet_length())
]

# untested
def encode_vigenere_char(inp_char, key_char):
    # untested
    x = letter_as_alphabet_index(key_char)
    y = letter_as_alphabet_index(inp_char)

    return VIGENERE_LOOKUP[y][x]

def symmetric_vigenere_pass(cipher_char, other_char):
    y = letter_as_alphabet_index(other_char)

    row = VIGENERE_LOOKUP[y]

    index = row.index(cipher_char)

    letter = get_alphabet()[index]

    return letter

def print_char_grid(inp):
    print("\n".join(["".join(l) for l in inp]))


def decode_vigenere(inp, key):
    repeated_key = repeat_key(key, len(inp))

    out = ""

    for key_char, crypt_char in zip(repeated_key, inp):
        # use symmetric_vigenere_pass
        y = letter_as_alphabet_index(key_char)

        row = VIGENERE_LOOKUP[y]

        index = row.index(crypt_char)

        letter = get_alphabet()[index]

        out += letter

    return out

def guess_key_from_crib(original, crib):
    key = ""

    for source_char, crib_char in zip(original, crib):
        key += symmetric_vigenere_pass(source_char, crib_char)

    return key


def repeat_key(key, length):
    out = ""

    for i in range(length):
        out += key[i % len(key)]

    return out

def letter_spacing(inp) -> dict[str, list[int]]:
    spacing = {

    }

    for letter in get_alphabet():
        spacing[letter] = single_letter_spacing(inp, letter)

    return spacing

def single_letter_spacing(inp, letter):
    spacing = []

    last = 0
    for i, char in enumerate(inp):
        if char == letter:
            spacing.append(i - last)
            last = i

    return spacing

def text_as_diffs(text):

    last = 0
    out = []
    for char in text:
        current = letter_as_alphabet_index(char) + 1

        out.append(current - last)
        last = current

    return out

class VigenereDecoder:
    def __init__(self, uncracked, expected_letter_frequency : dict, extra_words):
        self.uncracked = uncracked
        self.uncracked_diffs = text_as_diffs(uncracked)

        self.expected_letter_frequency = expected_letter_frequency

        self.extra_words = extra_words
    def get_points(self, guess_key):
        new = self.key_transform(guess_key)
        return search_for_hits(new, self.extra_words)

    def try_key_length(self, length): # test against known vigenere first
        groups = self.group_by_length(length)

        # measure frequency DISTRIBUTION between splits
        distributions = [assess_frequency_distribution(compare_frequency_text(x, self.expected_letter_frequency)) for x in groups]

        print(distributions)

        average_distribution = sum(distributions) / float(length)

        print(average_distribution)

        # if adequate then:

        # randomly choose sample spots
            # try to offset the ciphers to force some word hits
            # see how well it ranks (if >100 then print the key and save the key)

    def group_by_length(self, length):
        groups = [[] for _ in range(length)]

        for i, char in enumerate(self.uncracked):
            groups[i % length].append(char)

        return groups

    def key_transform(self, key):
        return decode_vigenere(self.uncracked, key)