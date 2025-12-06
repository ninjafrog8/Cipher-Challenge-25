from Tools.Substitution.substitution_decoder import *
from Tools.Ciphers import *
from Tools.Vigenere.vigenere_decoder import *
from Tools.Transposition.transposition_cipher_decoder import *
from Tools.Playfair.playfair_cipher import *

text = readftxt("8b", False)
text_stripped = readftxt("8b", True)

predicted_frequency = readj("7a_decoded_letter_frequency.json")

pretty_print(text)



# k = key_as_matrix("FACBN WZYXV RUTSQ EODKG PIMLH")

k = key_as_matrix("DICKENS")

print_rectangle(k)

out = playfair_transform_matrix(text, k)

pretty_print(out.replace(" ", ""))

# crack(text, k)