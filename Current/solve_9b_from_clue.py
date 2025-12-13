from Abstract.Identifier.identifier_util2 import Playfair
from Abstract.Identifier.properties import Properties, ioc
from Util.common_util import *
from Classes.Playfair.playfair_cipher import *

from Classes.book_cipher import *

text = read_plain("Current/9b.txt")


carol = read_plain_whitespace("Current/carol.txt")

words = search_compound_words(carol.split(" "), 3)


print(ioc(text))

best_score = 0
best_key = ""


for word in words:

# for word in ["former", "is"]:

    current_key = key_as_matrix(word)

    transformed = playfair_decrypt_matrix(text, current_key)
    prettier = fill_spaces(text, transformed.replace(" ", ""))

    # score = score_text(transformed)
    score = search_for_hits(prettier, extra_words)

    if score > best_score:
        best_key = current_key
        best_score = score

        playfair_display(transformed, text, current_key, score)

    elif score > 200:
        playfair_display(transformed, text, current_key, score)

playfair_display_auto(text, best_key, best_score)