from xml.etree.ElementTree import indent

from colorama import Fore, Back, Style

import json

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

def read(file_name : str):
    with open(file_name) as f:
        content = f.read()
    return content

def readf(file_name : str, nowhitespace=True):
    t = read(file_name).upper()
    if not nowhitespace: return t

    return t.replace(" ", "")

def readftxt(text_name : str, nowhitespace=True):
    return readf(text_name + ".txt", nowhitespace)

def plaintext(text : str, no_whitespace=True):
    letters = get_alphabet()

    text = "".join([x for x in text.upper() if x in letters or x == " "])

    if no_whitespace: return text.replace(" ", "")

    return text




def write(file_name : str, content : str):
    with open(file_name, "w") as f:
        f.write(content)

def overwrite_dict(file_name : str, dictionary : dict):
    with open(file_name, "w") as f:
        for key, value in dictionary.items():
            f.write(f"{key} -> {value}\n")

def dict_to_string(dictionary : dict):
    out = ""
    for key, value in dictionary.items():
        out += f"{key} -> {value}\n"
    return out

def rev_dict(inpdict):
    return {v: k for k, v in inpdict.items()}

def printd(inpdict):
    print(dict_to_string(inpdict))



JINDENT = 4

def readj(file_name : str):
    return json.loads(read(file_name))

def writej(file_name : str, dictionary : dict):
    write(file_name, json.dumps(dictionary, indent=JINDENT))

def pretty_print(long_paragraph, size = 200):
    print("\n")
    l = len(long_paragraph)
    for i in range(0, l, size):
        out = long_paragraph[i:i+size]
        if type(out) == list:
            print("".join(out))
        else:
            print(out)
    print("")

def pretty_print_string(long_paragraph, size = 200):
    out = ""

    def p (c : str):
        return f"\n{c}"

    out += p("\n")
    l = len(long_paragraph)
    for i in range(0, l, size):
        t = long_paragraph[i:i+size]
        if type(t) == list:
            out += p("".join(t))
        else:
            out += p(t)
    out += p("")
    return out

class AlphabetMap:

    def __init__(self):
        self.dict : dict[str, str] = {}

    def set_key(self, key, value, unsafe_values=False):

        if (is_letter_only(key) and (is_letter_only(value) or unsafe_values)):
            self.dict[key] = value

    def map(self, message : str) -> str:
        return cf(self.map_pretty(message))

    def map_pretty(self, message : str) -> str:
        new = []
        for letter in message:
            if is_letter_only(letter) and letter in list(self.dict.keys()):
                mapped = self.dict[letter]

                new.append(mapped)
            else:
                new.append(letter.lower())

        return "".join(new)

    def map_for_display(self, message : str) -> list[str]:
        new = []
        for letter in message:
            if is_letter_only(letter) and letter in list(self.dict.keys()):
                mapped = self.dict[letter]

                new.append(Fore.GREEN + mapped + Style.RESET_ALL)
            else:
                if letter in list(self.dict.values()):
                    new.append(Fore.RED + letter.lower() + Style.RESET_ALL)

                else:
                    new.append(letter.lower())

        return new

def wrap_in_color(text : str, color):
    return f"{color}{text}{Style.RESET_ALL}"