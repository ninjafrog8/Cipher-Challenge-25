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

class Playfair: #todo this should really be in playfair util and then made into properties
    @staticmethod
    def get_digrams(text):
        pairs = []

        text = text[:len(text) - (len(text) % 2)]

        for i in range(0, len(text), 2):
            pairs.append(text[i:i + 2])

        return pairs

    @staticmethod
    def digram_frequency_text(a):

        ad = Playfair.get_digrams(a)

        return digram_frequency_proportional(ad)

    @staticmethod
    def digram_distribution_text(a, b):
        ad = Playfair.get_digrams(a)
        bd = Playfair.get_digrams(b)

        ap = digram_frequency_proportional(ad)
        bp = digram_frequency_proportional(bd)

        compared_frequencies = ordered_frequency_diff_flexible(ap, bp)

        dist = assess_frequency_distribution(compared_frequencies)

        return dist

    # @staticmethod  # todo maybe distribution should be against itself??? eg if everything is 0.01 or equally different then maybe this is the better metric to see how well digram structure has been preserved or if its random
    # def digram_distribution(digrams):
    #     a = digram_frequency_proportional(digrams)
    #     b = digram_frequency_proportional(Playfair.get_digrams(Samples.ENGLISH))
    #
    #     compared_frequencies = ordered_frequency_diff_flexible(a, b)
    #
    #     return assess_frequency_distribution(compared_frequencies)