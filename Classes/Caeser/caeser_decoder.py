
from Classes.Ciphers import *

from Classes.FrequencyAnalysis.FrequencyAnalysis import *

def find_key(a : str, b : str) -> int:
    return diff(b, a)

# // we assume e should be the most common letter
def decrypt_via_frequency_analysis(text : str):

    common_letter = letter_frequency_sorted(text)[0][0]

    key = find_key(common_letter, "E")

    return decrypt(text, key)

def decrypt(text : str, key : int) -> str:
    return create_map(key).map(cf(text))


def create_map(shift : int) -> AlphabetMap:
    a = AlphabetMap()

    alphabet = get_alphabet()

    for i, letter in enumerate(alphabet):
        a.set_key(letter, alphabet[(i + shift) % len(alphabet)])

    return a


def main():
    text = input("Enter a.txt text: ")
    key = int(input("Enter a.txt key: "))

    print(decrypt(text, key))

