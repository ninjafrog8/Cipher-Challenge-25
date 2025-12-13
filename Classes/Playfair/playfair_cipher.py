from Abstract.FrequencyAnalysis.FrequencyAnalysis import *
from Classes.Playfair.playfair_util import PlayfairUtil

# todo playfair class (using obsidian playfair diagram)

def insert(s, index, value):
    return s[:index] + value + s[index:]



def test():
    text = "hide the gold in the tree stump"

    key = PlayfairUtil.key_as_matrix("PLAYFAIR EXAMPLE")

    transformed = PlayfairUtil.transform_matrix(text, key)

    print(transformed)

    print(plaintext(PlayfairUtil.transform_matrix(transformed, key, True)))
