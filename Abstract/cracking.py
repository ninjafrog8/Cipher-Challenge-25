from Abstract.FrequencyAnalysis.FrequencyAnalysis import search_for_hits
from Util.general_util import print_rectangle
from Util.Original.file_util import readj
from Util.Original.print_util import pretty_print, fill_spaces

EXTRA_WORDS = readj("Abstract/extra_words.json")


def score_key(text, key, decrypt_function, create_key_function, value_function):
    current_key = create_key_function(key)

    transformed = decrypt_function(text, current_key)

    score = value_function(transformed)

    return score, current_key, transformed


def score_key_display(text, key, decrypt_function, create_key_function, value_function):
    score, current_key, transformed = score_key(text, key, decrypt_function, create_key_function, value_function)
    brute_force_display(transformed, text, current_key, score)
    print(key)


# default_search_for_hits = lambda x: search_for_hits(x)


def dictionary_attack(text, words_for_key, decrypt_function, value_function=search_for_hits, create_key_function=lambda x: x, display_threshold=200):
    import math

    best_score = -math.inf
    best_key = ""

    l = len(words_for_key)

    i = 0
    for word in words_for_key:

        score, current_key, transformed = score_key(text, word, decrypt_function, create_key_function, value_function)

        print(i, l)

        if score > best_score:
            best_key = current_key
            best_score = score

            brute_force_display(transformed, text, current_key, score)

            print("NEW BEST")
            print(word, i)

        elif score > display_threshold:
            brute_force_display(transformed, text, current_key, score)

            print(word, i)

        i += 1

    transformed = decrypt_function(text, best_key)
    brute_force_display(transformed, text, best_key, best_score)
    return best_key, decrypt_function(text, best_key)


def brute_force_display(transformed, original_text, key, score):
    pretty_print(fill_spaces(original_text, transformed.replace(" ", "")))
    print(score)
    print_rectangle(key)


# def brute_force_display_auto(text, key, score):
#     transformed = playfair_decrypt_matrix(text, key)
#     brute_force_display(transformed, text, key, score)
