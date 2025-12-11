from Util.New.text_util import to_plaintext, to_plaintext_no_spaces
from text_util import *

import json

def read(file_name : str):
    with open(file_name) as f:
        content = f.read()
    return content

def readf(file_name : str, nowhitespace=True):
    t = read(file_name).upper()
    if not nowhitespace: return t

    return t.replace(" ", "")

def read_plain_whitespace(file_name : str):
    return to_plaintext(read(file_name))

def read_plain(file_name : str):
    return to_plaintext_no_spaces(read(file_name))

def readftxt(text_name : str, nowhitespace=True):
    return readf(text_name + ".txt", nowhitespace)


def write(file_name : str, content : str):
    with open(file_name, "w") as f:
        f.write(content)

JINDENT = 4

def readj(file_name : str):
    return json.loads(read(file_name))

def writej(file_name : str, dictionary : dict):
    write(file_name, json.dumps(dictionary, indent=JINDENT))