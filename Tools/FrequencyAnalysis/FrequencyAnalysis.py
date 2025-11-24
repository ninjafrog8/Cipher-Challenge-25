from Tools.Ciphers import *


def letter_frequency(input : str):
    out : dict[str, int] = {}

    for letter in input:
        if is_letter_only(letter):
            out[letter] = out.get(letter, 0) + 1

    return out

def letter_frequency_sorted(input : str):
    d = letter_frequency(input)
    return sort_items_by_frequency(d)

def sort_items_by_frequency (input : dict[str, int]):
    return sorted(input.items(), key=lambda x: x[1], reverse=True)


def possible_strings_by_frequency(input, substring):
    substring = cf(substring)

    possible_words = {}

    # smarter version could eliminate strings if we assume letters cant repeat
    for word in input.split(" "):
        if len(word) == len(substring):
            possible_words[word] = possible_words.get(word, 0) + 1

    return possible_words

def expected_frequency():
    return readj("expected_frequency.json")

def