from Classes.Substitution.substitution_decoder import *
from Classes.Ciphers import *
from Classes.Vigenere.vigenere_decoder import *
from Classes.Transposition.transposition_cipher_decoder import *
from Classes.Playfair.playfair_cipher import *

text = readftxt("8b", False)
text_stripped = readftxt("8b", True)

christmas_carol = plaintext(readftxt("christmas_carol", False), False)

predicted_frequency = readj("7a_decoded_letter_frequency.json")

words = christmas_carol.split(" ")

best_score = 0
best_key = ""

print(words)

for i, word in enumerate(words):
    for j in range(0, min(len(words) - i - 1, 5)):
        this_word = "".join(words[i:i + j])


        current_key = key_as_matrix(this_word)

        transformed = playfair_decrypt_matrix(text, current_key)
        prettier = fill_spaces(text, transformed.replace(" ", ""))

        score = score_text(transformed)
        # score = search_for_hits(prettier, extra_words)

        if score > best_score:
            best_key = current_key
            best_score = score

            playfair_display(transformed, text, current_key, score)

        elif score > 200:
            playfair_display(transformed, text, current_key, score)

playfair_display_auto(text, best_key, best_score)
# transformed = playfair_transform_matrix(text, best_key)
# playfair_display(transformed, text, best_key, best_score)


# pretty_print(fill_spaces(text, transformed.replace(" ", "")))
# print(best_score)
#
# print_rectangle(best_key)