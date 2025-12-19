import math
from re import search

from Abstract.Properties.evaluations import Evaluations
from Abstract.Properties.properties import Properties
from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Util.Original.file_util import read_plain, write
from Util.Original.print_util import pretty_print, pretty_print_string
from Util.Original.text_util import get_alphabet, plaintext

text = read_plain("Current/10a.txt")

weird = read_plain("Current/10a_weird_bits.txt")

pretty_print(text, size = 91, blocks=13)

v = VigenereDecoder.default(text)

# pretty_print(v.solve_at_key_length(13))

# DEFGHIJK

# def brute_force():
#     alphabet = {x for x in get_alphabet()}
#
#
#     for l in plaintext("DEFGHIJKLMNOP_QR"):
#         alphabet.remove(l)
#
#     def get(k): return v.key_transform(f"DEFGHIJKLMNOP_QR{(k + 'ZZZZZZZZZZZ')}"[:26])
#
#
#     current = ""
#
#     for i in range(11):
#         best = -math.inf
#         best_letter = ""
#
#
#         for l in [x for x in alphabet]:
#             last = current + l
#             this = get(last)
#             score = Evaluations.DIGRAPH_SCORE.calculate(this)
#
#             if score > best:
#                 best = score
#                 best_letter = l
#                 alphabet.remove(l)
#
#         current += best_letter
#
#     pretty_print(get(current), size = 91, blocks=13)
#     print(current)

# brute_force()


current = "DEFGHIJKLMNOP_QRSTUVWXYZABC"

out = v.key_transform(current)

write("Current/10a_out.txt", plaintext(out))

# display_text = pretty_print_string(text, 91, 13).split('\n')
# display_out = pretty_print_string(out, 91, 13).split('\n')
#
# join = "\n".join(["\n".join([a, b]) + '\n' for a, b in zip(display_text, display_out)])
#
# print(join)
#
# # pretty_print(out, size = 91, blocks=13)
#
# unsolved = "".join([text[i+13:i+26] for i in range(0, len(text), 26)])

# write("Current/10a_weird_bits.txt", unsolved)