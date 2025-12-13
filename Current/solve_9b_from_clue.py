from Abstract.Identifier.properties import ioc
from Abstract.cracking import brute_force_display, brute_force_display_auto, brute_force, score_key_display, \
    default_search_for_hits, EXTRA_WORDS
from Classes.Playfair.playfair_cipher import *

from Classes.book_cipher import *


def format(text : str):
    new = ""
    a = get_alphabet()

    for letter in text.upper():
        if letter in a:
            new += letter
        else:
            new += " "

    return new

# text = read_plain("Archived/Challenge 8/b/8b.txt")


carol = format(read("Current/carol.txt"))


text = read_plain("Current/9b.txt")

# print(carol)

# words = search_compound_words(carol.split(" "), 1)

words = carol.split(" ")

print(word for word in words)

# print(ioc(text))

decrypt_function = lambda t, k: playfair_decrypt_matrix(t, k)
create_key_function = lambda x: key_as_matrix(x)

# value_function = lambda x: search_for_hits(x.replace("X", ""), EXTRA_WORDS)
value_function = lambda x: score_text(x, "X")

key, output = brute_force(
    text,
    words,
    decrypt_function=decrypt_function,
    create_key_function=create_key_function,
    value_function=value_function,
    display_threshold=200
)

# for w in ["NOBLER", "ASPIRATIONS", "HAVE", "IS", "GOLDEN"]:
#     score_key_display(text, w, decrypt_function, create_key_function, default_search_for_hits)