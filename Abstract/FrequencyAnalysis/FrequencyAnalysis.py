from Util.common_util import *
from Abstract.polyalphabetic import AlphabetMap

def letter_frequency(inp):
    out : dict[str, float] = {}

    for letter in get_alphabet():
        out[letter] = 0.0

    for letter in inp:
        if is_letter_only(letter):
            out[letter] += 1.0

    return out

def letter_frequency_sorted(inp):
    d = letter_frequency(inp)
    return sort_items_by_frequency(d)

def letter_frequency_proportional(inp):
    d = letter_frequency(inp)

    for letter in get_alphabet():
        d[letter] /= (len(inp) / 100)

    return sorted_dict(d)

def sorted_dict(inp : dict[str, float], key = lambda x: x[1], reverse = True):
    s = sorted(inp.items(), key=key, reverse=reverse)

    d = {}

    for key, value in s:
        d[key] = value

    return d

def sort_items_by_frequency (inp : dict[str, float]):
    return sorted(inp.items(), key=lambda x: x[1], reverse=True)

# requires word boundaries
def possible_strings_by_frequency(inp, substring): # was for substitution cipher
    substring = cf(substring)

    possible_words = {}

    # smarter version could eliminate strings if we assume letters cant repeat
    for word in inp.split(" "):
        if len(word) == len(substring):
            possible_words[word] = possible_words.get(word, 0) + 1

    return possible_words

def expected_frequency():
    return readj("C:/Users/tomas/Desktop/Coding 22-09-25/Cipher-Challenge-25/Classes/FrequencyAnalysis/expected_frequency.json")

# def expected_frequency():
    # return readj("C:/Users/tomas/OneDrive/Desktop/Coding 22-09-25/Cipher-Challenge-25/Classes/FrequencyAnalysis/expected_frequency.json")

def frequency_analysis_map(inp : str):
    normal = sort_items_by_frequency(expected_frequency())
    current_count = sort_items_by_frequency(letter_frequency(inp))

    current = [(letter, round((count * 100) / len(inp), 3)) for letter, count in current_count]

    print(normal)
    print(current)

    # maybe rather than use order, just get closest match for a letter (using avg)
    # make it smarter by skipping values that are already accepted

    normal_letters = [letter for letter, freq in normal]
    current_letters = [letter for letter, freq in current]

    amap = AlphabetMap()

    for i, n, c in zip(range(len(normal_letters)), normal_letters, current_letters):
        amap.set_key(c, n)

    return amap

def compare_frequency_text(inp, comparison_frequency : dict[str, float]):
    d1 = letter_frequency_proportional(inp)

    return compare_frequencies(d1, comparison_frequency)

def compare_frequencies(freq1 : dict[str, float], freq2 : dict[str, float]):
    rev = rev_dict(freq2)
    proportions = list(freq2.values())

    new = {}

    indexes = {x: i for i, x in enumerate(freq1.keys())}

    for letter in get_alphabet():
        this_val = freq1[letter]
        this_index = indexes[letter]

        letter_diff = this_val - freq2[letter]

        closest_val = sorted(proportions, key=lambda x: abs(x - this_val))[0]
        closest_letter = rev[closest_val]

        new[letter] = {
            "letter_diff": letter_diff, # difference in frequency between this letter and its counterpart
            "closest_letter": closest_letter,
            "proportion": f"{this_val:.3f}",
            "match_diff": this_val - proportions[this_index] # difference in frequency between the nth letter from two sorted sources
        }

    return sorted_dict(new, lambda item: item[1]["proportion"], reverse=True)

# does not necessarily need to be sorted, or even use letters in its inputs
def ordered_frequency_diff_flexible(freq1 : dict[str, float], freq2 : dict[str, float]):

    proportions = list(sorted_dict(freq2).values())

    new = {}

    indexes = {x: i for i, x in enumerate(sorted_dict(freq1).keys())}

    for key in freq1.keys():
        this_val = freq1[key]
        this_index = indexes[key]

        new[key] = {
            "match_diff": this_val - proportions[this_index]
        }

    return new


def assess_frequency(compare : dict[str, dict]):

    return sum([abs(x["letter_diff"]) for x in compare.values()])

def assess_frequency_distribution(compare : dict[str, dict]):
    return sum([abs(x["match_diff"]) for x in compare.values()])

def assess_frequency_distribution_text(inp1, against :  dict[str, float]):

    analysis = compare_frequency_text(inp1, against)
    return assess_frequency_distribution(analysis)


# once an environment is setup or learn how to make a file path from repo, this can be a file
ENGLISH_WORDS = [
    "THE",
    "DEAR",
    "YOU",
    "YOUR",
    "ARE",
    "HE",
    "TELL",
    "TO",
    "THIS",
    "THEIR",
    "THEY",
    "AND",
    "OUR",
    "FOR",
    "MYDEAR",
    "WILL",
    "MY",
    "ONLY",
    "IAM",
    "AM",
    "WHICH",
    "BUT",
    "BECAUSE"
    "THAT",
]

# uses triple points for supplied words and based on length
def search_for_hits(inp : str):
    additional_words = readj("Abstract/extra_words.json")

    points = 0

    for word in ENGLISH_WORDS:
        points += inp.count(word) * len(word)

    for word in additional_words:
        points += inp.count(word) * 3 * len(word)

    return points

def digram_frequency_proportional(pairs):
    l = len(pairs)
    add = 100.0 / l

    out : dict[str, float] = {}

    for a in get_alphabet():
        for b in get_alphabet():
            out[a + b] = 0.0

    for pair in pairs:

        out[pair] += add

    return sorted_dict(out)