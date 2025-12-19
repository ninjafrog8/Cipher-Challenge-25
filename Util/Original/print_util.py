from Util.Original.text_util import plaintext
from Util.general_util import *

def printd(inpdict):
    print(dict_to_string(inpdict))

def pretty_print(long_paragraph, size = 200, blocks = -1):
    # def f(t):
    #     if type(t) == list:
    #         return "".join(t)
    #     return t

    if blocks != -1:

        split = [long_paragraph[i:i+blocks] for i in range(0, len(long_paragraph), blocks)]

        long_paragraph = " ".join(split)

    print("\n")
    l = len(long_paragraph)
    for i in range(0, l, size):
        out = long_paragraph[i:i+size]
        if type(out) == list:
            print("".join(out))
        else:
            print(out)
    print("")

def pretty_print_string(long_paragraph, size = 200, blocks = -1):
    out = ""

    if blocks != -1:

        split = [long_paragraph[i:i+blocks] for i in range(0, len(long_paragraph), blocks)]

        long_paragraph = " ".join(split)

    def p (c : str):
        return f"\n{c}"

    # out += p("\n")
    l = len(long_paragraph)
    for i in range(0, l, size):
        t = long_paragraph[i:i+size]
        if type(t) == list:
            out += p("".join(t))
        else:
            out += p(t)
    out += p("")
    return out

# todo print in blocks of 5 for easier reading



def fill_spaces(original, new):
    out = ""

    queue = [x for x in new]

    for char in plaintext(original, False):
        if char == " ":
            out += " "
        else:
            out += queue.pop(0)

    return out