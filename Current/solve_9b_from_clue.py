from Abstract.Identifier.properties import ioc
from Abstract.cracking import brute_force_display, brute_force_display_auto, brute_force, score_key_display, \
    default_search_for_hits
from Classes.Playfair.playfair_cipher import *

from Classes.book_cipher import *

text = read_plain("Current/9b.txt")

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

print(carol)

words = search_compound_words(carol.split(" "), 7)

print(ioc(text))

decrypt_function = lambda t, k: playfair_decrypt_matrix(t, k)
create_key_function = lambda x: key_as_matrix(x)

# key, output = brute_force(
#     text,
#     words,
#     decrypt_function=decrypt_function,
#     create_key_function=create_key_function
# )

for w in ["NOBLER", "ASPIRATIONS", "HAVE", "IS"]:
    score_key_display(text, w, decrypt_function, create_key_function, default_search_for_hits)