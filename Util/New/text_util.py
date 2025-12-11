

# todo - seperating this from original is silly, replace 'original'
class Alphabet:
    LETTERS = [chr(x) for x in range(ord('A'), ord('Z') + 1)]


def to_plaintext(text : str):
    return "".join([x for x in text.upper() if x in Alphabet.LETTERS or x == ' '])

def to_plaintext_no_spaces(text : str):
    return to_plaintext(text.replace(" ", ""))