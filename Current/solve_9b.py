from Abstract.Identifier.identifier_util2 import Playfair
from Abstract.Identifier.properties import Properties
from Util.common_util import *
from Classes.Playfair.playfair_cipher import *


text = read_plain("Current/9b.txt")

pretty_print(text)

Properties.DIGRAM_FREQ_DISTRIBUTION.display_print_outcome(text)

digrams = Playfair.get_digrams(text)

freq = Playfair.digram_frequency_text(text)

most_common_keys = list(freq.keys())[:5]


def digram_alph(s):
    if ord(s[0]) < ord(s[1]):
        return s
    else:
        return s[1] + s[0]

def most_reversed_keys():
    map = {}

    for a in digrams:
        count = 0
        for b in digrams:
            if a == b[::-1]:
                count += 1

        map[digram_alph(a)] = count

    return sorted_dict(map, reverse=True)

matches = {}
def add_crib(pair, rep):

    print(pair)

    count = 0
    rev = 0

    matches[pair] = rep
    printd(matches)

    for i, d in enumerate(digrams):

        if d == pair[::-1]:

            digrams[i] = rep[::-1]
            rev += 1

        elif d == pair:
            digrams[i] = rep
            count += 1

    global text
    text = "".join(digrams)

    print(count, rev)

reversed_digram_count = most_reversed_keys()

writej("Current/9b_reversed_digram_count.json", reversed_digram_count)
writej("Current/9b_digram_freq.json", freq)

add_crib(most_common_keys[0], "TH")

add_crib(most_common_keys[1], "HE")

add_crib("DT", "RE")

pretty_print(text)