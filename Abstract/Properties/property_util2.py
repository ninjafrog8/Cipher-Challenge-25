from Abstract.FrequencyAnalysis.FrequencyAnalysis import *
from Abstract.samples import Samples


class Util:
    @staticmethod
    def count_duplicates(text):
        t = text

        pairs = [(char, t[i + 1]) for i, char in enumerate(t) if i < len(t) - 1]
        return Util.count_duplicates_pairs(pairs)

    @staticmethod
    def count_duplicates_pairs(pairs):
        return [a == b for a, b in pairs].count(True)

class Digrams: #todo this should really be in playfair util and then made into properties
    @staticmethod
    def get_digrams(text):
        pairs = []

        text = text[:len(text) - (len(text) % 2)]

        for i in range(0, len(text), 2):
            pairs.append(text[i:i + 2])

        return pairs

    @staticmethod
    def digram_frequency_text(a):

        ad = Digrams.get_digrams(a)

        return digram_frequency_proportional(ad)

    @staticmethod
    def digram_distribution_text(a, b):
        ad = Digrams.get_digrams(a)
        bd = Digrams.get_digrams(b)

        ap = digram_frequency_proportional(ad)
        bp = digram_frequency_proportional(bd)

        compared_frequencies = ordered_frequency_diff_flexible(ap, bp)

        dist = assess_frequency_distribution(compared_frequencies)

        return dist

def ioc(text): # 1.7
    freq = letter_frequency(text)

    run = 0
    for l in get_alphabet():
        run += freq[l] * (freq[l] - 1)

    close = (run * 26) / (len(text) * (len(text) - 1))
    return close

def repeating_substrings_occurrences(text, min_length = 3, max_length=5):
    initial = {}

    for j in range(min_length, max_length + 1):
        for i in range(len(text) - j + 1):
            substring = text[i:i + j]
            initial[substring] = initial.get(substring, 0) + 1

    final = {}
    for substring, count in initial.items():
        if count > 1: final[substring] = count

    return sorted_dict(final)

