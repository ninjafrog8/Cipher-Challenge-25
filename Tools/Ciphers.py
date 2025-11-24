from colorama import Fore, Back, Style

def get_alphabet():
    return [chr(x) for x in range(ord('A'), ord('Z') + 1)]

def is_letter_only(letter):
    num = ord(format_text(letter))
    return ord('A') <= num <= ord('Z')


def alphabet_length():
    return len(get_alphabet())


def format_text(text) -> str:
    return text.upper()

def diff(a : str, b : str):
    return ord(b) - ord(a)

def read(file_name : str):
    with open(file_name) as f:
        content = f.read()
    return content

def overwrite_dict(file_name : str, dictionary : dict):
    with open(file_name, "w") as f:
        for key, value in dictionary.items():
            f.write(f"{key} -> {value}\n")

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



class AlphabetMap:

    def __init__(self):
        self.dict : dict[str, str] = {}

    def set_key(self, key, value):

        if (is_letter_only(key) and is_letter_only(value)):
            self.dict[key] = value

    def map(self, message : str) -> str:
        format_text(self.map_pretty(message))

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