from Abstract.FrequencyAnalysis.FrequencyAnalysis import search_for_hits
from Classes.Playfair.playfair_cipher import fill_spaces, extra_words
from Classes.Playfair.playfair_util import playfair_decrypt_matrix
from Util.general_util import print_rectangle
from Util.Original.file_util import readj
from Util.Original.print_util import pretty_print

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


default_search_for_hits = lambda x: search_for_hits(x, EXTRA_WORDS)


def brute_force(text, words_for_key, decrypt_function, value_function=default_search_for_hits,
                create_key_function=lambda x: x, display_threshold=200):
    best_score = 0
    best_key = ""

    i = 0
    for word in words_for_key:

        score, current_key, transformed = score_key(text, word, decrypt_function, create_key_function, value_function)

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

    brute_force_display_auto(text, best_key, best_score)
    return best_key, decrypt_function(text, best_key)


def brute_force_display(transformed, original_text, key, score):
    pretty_print(fill_spaces(original_text, transformed.replace(" ", "")))
    print(score)
    print_rectangle(key)


def brute_force_display_auto(text, key, score):
    transformed = playfair_decrypt_matrix(text, key)
    brute_force_display(transformed, text, key, score)
