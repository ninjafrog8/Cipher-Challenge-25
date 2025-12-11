from Util.common_util import *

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
