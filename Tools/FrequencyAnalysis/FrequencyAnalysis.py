from Tools.Ciphers import *


def letter_frequency(inp : str):
    out : dict[str, float] = {}

    for letter in inp:
        if is_letter_only(letter):
            out[letter] = out.get(letter, 0) + 1

    return out

def letter_frequency_sorted(inp : str):
    d = letter_frequency(inp)
    return sort_items_by_frequency(d)

def sort_items_by_frequency (inp : dict[str, float]):
    return sorted(inp.items(), key=lambda x: x[1], reverse=True)


def possible_strings_by_frequency(inp, substring):
    substring = cf(substring)

    possible_words = {}

    # smarter version could eliminate strings if we assume letters cant repeat
    for word in inp.split(" "):
        if len(word) == len(substring):
            possible_words[word] = possible_words.get(word, 0) + 1

    return possible_words

def expected_frequency():
    return readj("C:/Users/tomas/Desktop/Coding 22-09-25/Cipher-Challenge-25/Tools/FrequencyAnalysis/expected_frequency.json")

# def expected_frequency():
#     return readj("C:/Users/tomas/OneDrive/Desktop/Coding 22-09-25/Cipher-Challenge-25/Tools/FrequencyAnalysis/expected_frequency.json")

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
