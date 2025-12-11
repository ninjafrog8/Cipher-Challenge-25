
from Util.general_util import *

def printd(inpdict):
    print(dict_to_string(inpdict))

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

# todo print in blocks of 5 for easier reading