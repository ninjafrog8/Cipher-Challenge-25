from colorama import Fore

from Abstract.FrequencyAnalysis.FrequencyAnalysis import sorted_dict
from Abstract.Identifier.identifier import Identify
from Abstract.Properties.properties import Properties
from Abstract.Properties.property_util2 import ioc
from Abstract.samples import Samples
from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Util.Original.file_util import read, read_plain, write
from Util.Original.print_util import pretty_print, printd
from Util.Original.text_util import letter_as_alphabet_index, get_alphabet, wrap_letter_from_index
from Util.general_util import wrap_in_color


def elements_to_groups(elements, size):
    pairs = [elements[i:i + size] for i in range(0, len(elements), size)]
    return pairs

def elements_to_groups_unique(elements, size):

    groups = elements_to_groups(elements, size)

    return groups, sorted(set(groups))

def element_frequency(elements):

    freq = {}

    for e in set(elements):
        freq[e] = elements.count(e)

    return sorted_dict(freq)

def remap_elements_frequency(elements1, elements2):

    dict = {}

    f1 = element_frequency(elements1)
    f2 = element_frequency(elements2)

    for a, b in zip(f1.keys(), f2.keys()):
        dict[a] = b

    return [dict[a] for a in elements1]

def manipulate_letter_group(f, g):
    return [[a, f(b)] for a, b in g]

def return_letter_groups(f, g):
    return [f(b) for a, b in g]

def perform_on_letters(f, g):
    var = [[f(y) for y in b] for a, b in g]

def perform_on_numbers(f, g):
    var = [f(a) for a, b in g]


RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', 'X', 'J', 'Q', 'K', 'A']
# RANKS = ['A', '2', '3', '4', '5', '6', '7', '8', '9', 'X', 'J', 'Q', 'K']

POINTS = {
    '2': 2,
    '3': 3,
    '4': 4,
    '5': 5,
    '6': 6,
    '7': 7,
    '8': 8,
    '9': 9,
    'X': 10,
    'J': 11,
    'Q': 12,
    'K': 13,
    'A': 14
}

SUITS = ['C', 'D', 'H', 'S']


class Challenge10b:
    def __init__(s, file):
        s.text_full = read(f"Current/{file}").replace(" ", "")
        s.text = read_plain(f"Current/{file}")

        s.groups = []
        s.groups_numbers = []
        s.get_groups()

        # LETTER SET
        s.letters_contained = set()
        perform_on_letters(lambda x: s.letters_contained.add(x), s.groups)
        s.letters_contained = sorted(list(s.letters_contained))

        # NUMBER SET
        s.numbers_contained: set = set()
        perform_on_numbers(lambda x: s.numbers_contained.add(int(x)), s.groups_numbers)

        # SYMBOLS

        s.symbols = s.numbers_contained.union(s.letters_contained)

        # MORE GROUPS
        s.groups_index = manipulate_letter_group(
            lambda g: [[letter_as_alphabet_index(p) for p in s.letters_contained].index(x) for x in g], s.groups_numbers)

        # LARGER SYMBOLS

        s.pairs, s.unique_pairs = elements_to_groups_unique(s.text_full, 2)

        s.quads, s.unique_quads = elements_to_groups_unique(s.text_full, 4)

        # SYMBOL POSITION PATTERNS

        s.pos_dict = {}
        for symbol in s.symbols:
            s.pos_dict[str(symbol)] = []
        for i, symbol in enumerate(s.text_full):
            s.pos_dict[symbol].append(i)


        s.pos_diff = s.pos_dict.copy()
        for key, value in s.pos_diff.items():
            s.pos_diff[key] = sorted(set([b - a for a, b in zip(value, value[1:])]))



        s.symbols_at_quad_position = {x: [] for x in range(1, 5)}
        s.symbol_quad_positions = s.pos_dict.copy()

        for key, value in s.symbol_quad_positions.items():
            pos = set((a % 4) + 1 for a in value)
            s.symbol_quad_positions[key] = pos

            [s.symbols_at_quad_position[x].append(key) for x in pos]

        for p in range(1, 5):
            s.symbols_at_quad_position[p] = sorted(set(s.symbols_at_quad_position[p]))

        s.to_display()
    def get_groups(s):
        current = []
        for l in s.text_full:
            if l in [str(x) for x in range(10)]:
                s.groups.append(current)
                current = [int(l), ""]

            elif l in get_alphabet():
                current[1] += l

        s.groups = s.groups[1:]

        s.groups_numbers = manipulate_letter_group(lambda x: [letter_as_alphabet_index(y) for y in x], s.groups)

    def to_display(s):

        print(s.letters_contained)


        print(s.numbers_contained)
        print(len(s.numbers_contained))

        # print(s.groups_numbers)
        # print(s.groups)

        print("\n")

    def groups_by_num(s) -> list[ list[str]]:
        o = []
        for n in s.numbers_contained:
            # manipulate_letter_group(lambda x: len(x), s.groups_index)

            only_n = ["".join(b) for a, b in s.groups if a == n]
            o.append(only_n)

        return o

    def testing1(s):



        print(manipulate_letter_group(lambda x: len(x), s.groups_index))

        # only_seven = ["".join(b) for a, b in s.groups if a == 5]
        # print(only_seven)
        #
        # print(ioc("".join(only_seven)))

        print(s.groups_by_num()[5])


        print("IOCs")
        print(ioc(s.text))
        print([ioc("".join(g)) for g in s.groups_by_num()])

        ultimate = set()
        sets = []
        for g in s.groups_by_num():
            sets.append(set(g))
            ultimate = ultimate.union(set(g))

        print("Sets")

        print(sets)
        print([len(g) for g in s.groups_by_num()])
        print([len(list(s)) for s in sets])
        print(sum([len(list(s)) for s in sets]))

        print("All code sets")

        print(len(ultimate))
        print(ultimate)

    def testing2(self):

        print([x[0] for x in self.groups_numbers])

        p = [(i, l, letter_as_alphabet_index(l)) for i, l in enumerate(self.text)]
        # print(p)


        p = [(i, l, letter_as_alphabet_index(l)) for i, l in enumerate(self.text_full) if l != ' ']
        # print(p)

        pos = [x for x in p if x[1] == 'S']

        print(pos)
        print(len([x for x in pos if x[0] % 2 == 0]), len([x for x in pos if x[0] % 2 != 0]))

    def testing3(self):

        l = 'X'

        positions = set()
        arrangements = set()
        full = []

        for a, b in self.groups:
            if l in b:
                current = [i for i, c in enumerate(b) if c == l]
                full.append(current)
                positions = positions.union(set(current))
                arrangements.add(tuple(current))

        print(sorted(positions))
        print(sorted(arrangements))
        print(len(arrangements))
        print(full)

        # print(Properties.REPEATING_SUBSTRINGS_MAX.calculate(self.text))
        #
        # print(Properties.REPEATING_SUBSTRINGS_MAX.calculate(self.text_full)) todo

    def duplicate_pairs(self):
        pairs, unique = self.get_pairs()

        pair_pairs = [pairs[i:i+2] for i in range(0, len(pairs) - 1, 2)]
        duplicate_pair_pairs = [a for a, b in pair_pairs if a == b]


        any_consecutive = [pairs[i:i+2] for i in range(0, len(pairs) - 1, 1)]
        duplicate_any_consecutive = [a for a, b in any_consecutive if a == b]

        print(pair_pairs)
        print(any_consecutive)

        return duplicate_any_consecutive, duplicate_pair_pairs

        # return [x for x, y in zip(pairs, pairs[1:]) if x == y]

    def extended_symbol_playfair(self):
        elements = self.get_pairs()[0]

        any_consecutive, from_pairs = self.duplicate_pairs()

        print("IS EVEN", len(elements) % 2 == 0)
        print("DUPLICATES", len(any_consecutive))
        print("DIGRAM DUPLICATES", len(from_pairs))
        #
        # Properties.IOC.display_print_outcome(elements)
        #
        # Properties.DUPLICATE_LETTER_AVERAGE.display_print_outcome(elements)

    def count_english_digrams(self, text):

        expected_size = len(self.text_full) // 2

        sample = text[50:expected_size]

        pairs = elements_to_groups(sample, 2)
        unique = set(pairs)

        # print(len(unique), unique)
        return pairs, unique

    def testing4(self):
        groups, groups_unique = self.get_pairs()

        print([x[0] for x in groups_unique if x[0]])

        print([x[1] for x in groups_unique if x[1]])
        # print(self.text_full)

        print(sorted(groups_unique))

        print(len(groups_unique))
    def testing5(self):

        groups, groups_unique = self.get_pairs()

        # print([letter_as_alphabet_index(x[0]) for x in unique if x[0] in get_alphabet()])

        # print([letter_as_alphabet_index(x[1]) for x in unique if x[1] in get_alphabet()])

        # print(self.duplicate_pairs())
        # print(len(self.duplicate_pairs()))

        print(self.text_full)

        # print(sorted(unique))
        #
        # print(len(unique))

        english_pairs, english_unique = self.count_english_digrams(Samples.ENGLISH)

        difreq = element_frequency(english_pairs)
        # print(difreq)

        ordered = [a for a, b in difreq.items()]

        write("Current/hillclimb/english_pairs.txt", "\n".join(ordered))

        remap = {
            "2CKS": "TH",
            "7CXS": "HE",
            "8D5S": "IN",
            "4H5S": "AT"
        }

        def remap_letter(a):
            return wrap_in_color(remap[a], Fore.RED) if a in remap else a

        pretty_print([remap_letter(x) for x in groups])


    def testing6(self):
        groups, groups_unique = self.get_pairs()

        with open(f"Current/hillclimb/10b_plain.txt", "w") as f:
            f.write("".join(groups))

    def testing(self):
        pairs, unique = self.get_pairs()

        self.extended_symbol_playfair()

        print(self.ioc(self.text_full, 4))

        print(self.ioc(Samples.ENGLISH, 2))

    def get_pairs(s):
        unique_pairs = set()

        size = 2
        # pairs = [s.text_full[i:i + size] for i in range(0, len(s.text), size)]
        pairs = elements_to_groups(s.text_full, size)

        [unique_pairs.add(x) for x in pairs]

        unique_pairs = sorted(unique_pairs)

        character_map = get_alphabet()

        # to_text = "".join([character_map[unique_pairs.index(x) % 26] for i, x in enumerate(pairs)])

        # print(to_text)

        return pairs, unique_pairs

    def ioc(self, elements, size = 4):

        # print(symbol_size)

        pairs, unique = elements_to_groups_unique(elements, size)
        # symbol_size = 52
        symbol_size = len(unique)

        freq = {}

        for s in unique:
            freq[s] = pairs.count(s)

        # print(freq)

        run = 0
        for l in unique:
            run += freq[l] * (freq[l] - 1)

        close = (run * symbol_size) / (len(pairs) * (len(pairs) - 1))
        return close

    def ioc_elements(self, elements):

        return self.ioc(tuple(elements), 1)

    def pair_as_card_index(self, pair):

        s = SUITS.index(pair[1])
        r = RANKS.index(pair[0])

        return s * 13 + r


    def testing7(self):
        self.testing4()

        print("\n")
        #
        # print([x[0] for x in self.pairs])
        #
        # print([x[1] for x in self.pairs])

        printd(self.pos_dict)

        printd(self.pos_diff)

        printd(self.symbols_at_quad_position)

        printd(self.symbol_quad_positions)

        # sections = elements_to_groups(self.quads, 13)
        #
        # print([len(x) - len(set(x)) for x in sections])

        using_cards = "".join([wrap_letter_from_index(self.pair_as_card_index(x)) for x in self.pairs])
        print(using_cards)

        print(ioc(using_cards))
        #
        print([VigenereDecoder.default(using_cards).try_key_length_ioc(k) for k in range(1, 100)])

        # pairs, unique_pairs = elements_to_groups(using_cards, 2)
        print(sum([1 for a, b in zip(using_cards, using_cards[1:]) if a == b]))
        print(Properties.COUNT_DIGRAM_DUPLICATES.calculate(using_cards))

        # cards = elements_to_groups(using_cards, 2)
        cards = self.pairs

        pile = elements_to_groups(cards, 2)

        # states = zip(pile, pile[1:])
        #
        # print([['*' if x == y else y[0] for x, y in zip(a, b)] for a, b in states])
        #
        # print([['*' if x[1] == y[1] else y[1] for x, y in zip(a, b)] for a, b in zip(pile, pile[1:])])

        print("\n".join([(" ".join(g)) for g in elements_to_groups(cards, 4)]))

        values = [sum([RANKS.index(x[0]) + 1 for x in g]) for g in pile]
        print(sorted(set(values)))

        letters = "".join([wrap_letter_from_index(n) for n in values])
        # print(letters)

        # print(ioc(letters))

        ranks = [x[0] for x in cards]
        suits = [x[1] for x in cards]

        print(ranks)
        print(suits)

        duplicates = lambda x: [a for a, b in zip(x, x[1:]) if a == b]

        print([a for a, b in zip(ranks, ranks[1:]) if a == b])
        print([a for a, b in zip(suits, suits[1:]) if a == b])

        # identify = Identify(letters)
        # identify.assess_vigenere()
        # identify.assess_playfair()

        # print([['*' if x == y else RANKS.index(y[0]) - RANKS.index(x[0]) for x, y in zip(a, b)] for a, b in states])

# SCJHCKSCSDXSDSHKSHSDKSXCQHDXSXDAS