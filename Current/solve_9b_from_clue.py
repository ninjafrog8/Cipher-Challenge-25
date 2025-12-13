from Abstract.Identifier.identifier import Identify
from Abstract.Properties.properties import Evaluations, Properties
from Abstract.cracking import dictionary_attack
from Classes.Playfair.playfair_cipher import *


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

text = read_plain("Current/9b.txt")[::-1]


words = carol.split(" ")

print(word for word in words)

likely = ["NOBLER", "ASPIRATIONS", "HAVE", "IS", "GOLDEN"]

PlayfairUtil.dictionary_attack(text, words, lambda x: Identify(x).assess_vigenere(quiet=True))

# PlayfairUtil.dictionary_attack(text, words, lambda x: -abs(1.7 - Properties.IOC.test(x)))

# PlayfairUtil.dictionary_attack(text, words)


# for w in ["NOBLER", "ASPIRATIONS", "HAVE", "IS", "GOLDEN"]:
#     score_key_display(text, w, decrypt_function, create_key_function, default_search_for_hits)