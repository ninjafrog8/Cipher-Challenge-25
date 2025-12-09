from Classes.Substitution.substitution_decoder import *
from Classes.Ciphers import *
from Classes.Vigenere.vigenere_decoder import *
from Classes.Transposition.transposition_cipher_decoder import *
from Classes.Playfair.playfair_cipher import *

text = readftxt("8b", False)
text_stripped = readftxt("8b", True)

predicted_frequency = readj("7a_decoded_letter_frequency.json")

pretty_print(text)

def test(key):

    k = key_as_matrix(key)

    transformed = playfair_decrypt_matrix(text, k)

    score = score_text(transformed)

    playfair_display(transformed, text, k, score)

# test("GOLDEN")

out = playfair_decrypt(text, "GOLDEN")

prettier = fill_spaces(text, out.replace(" ", ""))

write("8b_decoded.txt", prettier)

# test("FACBN WZYXV RUTSQ EODKG PIMLH")

