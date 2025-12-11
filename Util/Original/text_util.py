

def get_alphabet():
    return [chr(x) for x in range(ord('A'), ord('Z') + 1)]

def is_letter_only(letter):
    num = ord(cf(letter))
    return ord('A') <= num <= ord('Z')

def wrap_letter_from_index(index):
    return chr(ord('A') + (index % alphabet_length()))

def letter_as_alphabet_index(letter):
    return ord(cf(letter)) - ord('A')

def alphabet_length():
    return len(get_alphabet())

def cf(text) -> str:
    return text.upper() # strip

def diff(a : str, b : str):
    return ord(b) - ord(a)

def plaintext(text : str, no_whitespace=True):
    letters = get_alphabet()

    text = "".join([x for x in text.upper() if x in letters or x == " "])

    if no_whitespace: return text.replace(" ", "")

    return text