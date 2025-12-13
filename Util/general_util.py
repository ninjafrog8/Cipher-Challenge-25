from colorama import Fore, Back, Style


## IDK
def wrap_in_color(text : str, color):
    return f"{color}{text}{Style.RESET_ALL}"


## DICTS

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


## PRINTING
def rectangle_as_string(matrix):
    return "\n".join(["".join(line) for line in matrix])


def print_rectangle(matrix):
    print(rectangle_as_string(matrix))



