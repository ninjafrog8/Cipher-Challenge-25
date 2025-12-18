from Abstract.Properties.evaluations import Evaluations
from Abstract.cracking import dictionary_attack
from Util.Original.text_util import plaintext, get_alphabet


class PlayfairUtil:

    @staticmethod
    def key_as_matrix(key):
        key = plaintext(key, True)

        out_key = ""
        for char in key:
            c = char
            if c == "J": c = "I"

            if not c in out_key:
                out_key += c

        alph = get_alphabet()

        for char in alph:
            if not char in out_key and char != "J":
                out_key += char

        matrix = [[out_key[(5 * y) + x] for x in range(5)] for y in range(5)]

        # matrix = [[out_key[(5 * y) + x] for y in range(5)] for x in range(5)]

        return matrix

    @staticmethod
    def key_as_matrix_variations(key, rev_alphabet = False, rev_end = False):
        key = plaintext(key, True)

        out_key = ""
        for char in key:
            c = char
            if c == "J": c = "I"

            if not c in out_key:
                out_key += c

        alph = get_alphabet()[::-1] if rev_alphabet else get_alphabet()

        for char in alph:
            if not char in out_key and char != "J":
                out_key += char

        if rev_end: out_key = out_key[::-1]

        matrix = [[out_key[(5 * y) + x] for x in range(5)] for y in range(5)]

        # matrix = [[out_key[(5 * y) + x] for y in range(5)] for x in range(5)]

        return matrix

    class Private:
        @staticmethod
        def find_char_in_key(char, key: list[list[str]]) -> tuple[int, int] | None:
            char = plaintext(char)[0]

            char = char.replace("J", "I")

            for y, row in enumerate(key):
                if char in row: return row.index(char), y

            return None

        @staticmethod
        def playfair_digraphs_from_text(text: str, between_padding: str = "X", end_padding: str = "X", replace_j=True):
            out = []

            text = plaintext(text).replace("J", "I" if replace_j else "J")

            i = 0

            while i <= len(text) - 1:
                if i == len(text) - 1:
                    out.append(f"{text[i]}{end_padding}")

                else:

                    if text[i] == text[i + 1]:  # might fall apart if duplicate letters are same as between padding
                        new = [x for x in text]
                        new.insert(i + 1, between_padding)

                        text = "".join(new)

                    current = text[i:i + 2]
                    out.append(current)

                i += 2

            return out

        @staticmethod
        def shift_and_wrap(n, offset, wrap=5):
            return (n + offset) % wrap

    @staticmethod
    def transform(text, key: str, reverse=False) -> str:
        key = PlayfairUtil.key_as_matrix(key)
        return PlayfairUtil.transform_matrix(text, key, reverse)

    @staticmethod
    def decrypt(text, key: str) -> str:
        return PlayfairUtil.transform(text, key, True)

    @staticmethod
    def decrypt_matrix(text, key: list[list[str]]):
        return PlayfairUtil.transform_matrix(text, key, True)

    @staticmethod
    def transform_matrix(text, key: list[list[str]], reverse=False):
        digrams = PlayfairUtil.Private.playfair_digraphs_from_text(text)  ## todo - maybe should not use padding characters for duplicates when decrypting (reverse=True) but rather cause an error (impossible)

        output = ""

        rowcolumn_shift = -1 if reverse else 1

        for a, b in digrams:
            ax, ay = PlayfairUtil.Private.find_char_in_key(a, key)
            bx, by = PlayfairUtil.Private.find_char_in_key(b, key)

            # RECTANGLE
            # | ---> |
            # | <--- |
            if ax != bx and ay != by:
                newa = key[ay][bx]
                newb = key[by][ax]

                output += newa + newb + " "

            # COLUMNS
            # | \/  A |
            # | \/  B |
            # | \/  * |
            elif ax == bx and ay != by:
                neway = PlayfairUtil.Private.shift_and_wrap(ay, rowcolumn_shift)
                newby = PlayfairUtil.Private.shift_and_wrap(by, rowcolumn_shift)

                output += key[neway][bx] + key[newby][bx] + " "

            # ROWS
            # | A -> B -> C |
            elif ax != bx and ay == by:
                newax = PlayfairUtil.Private.shift_and_wrap(ax, rowcolumn_shift)
                newbx = PlayfairUtil.Private.shift_and_wrap(bx, rowcolumn_shift)

                output += key[ay][newax] + key[ay][newbx] + " "

            else:
                Exception("MY ERROR: Invalid digrams (check if pairs are the same)")

        return output

    def transform_matrix_variations(text, key: list[list[str]], reverse=False):
        digrams = PlayfairUtil.Private.playfair_digraphs_from_text(text)  ## todo - maybe should not use padding characters for duplicates when decrypting (reverse=True) but rather cause an error (impossible)

        output = ""

        rowcolumn_shift = -1 if reverse else 1

        for a, b in digrams:
            ax, ay = PlayfairUtil.Private.find_char_in_key(a, key)
            bx, by = PlayfairUtil.Private.find_char_in_key(b, key)

            # RECTANGLE
            # | ---> |
            # | <--- |
            if ax != bx and ay != by:
                newa = key[ay][bx]
                newb = key[by][ax]

                output += newa + newb + " "

            # COLUMNS
            # | \/  A | shifted right in 9b
            # | \/  B |
            # | \/  * |
            elif ax == bx and ay != by:
                # neway = PlayfairUtil.Private.shift_and_wrap(ay, rowcolumn_shift)
                # newby = PlayfairUtil.Private.shift_and_wrap(by, rowcolumn_shift)

                newx = PlayfairUtil.Private.shift_and_wrap(ax, 1)

                output += key[ay][newx] + key[by][newx] + " "

            # ROWS
            # | A -> B -> C |
            elif ax != bx and ay == by:
                newax = PlayfairUtil.Private.shift_and_wrap(ax, rowcolumn_shift)
                newbx = PlayfairUtil.Private.shift_and_wrap(bx, rowcolumn_shift)

                output += key[ay][newax] + key[ay][newbx] + " "

            else:
                Exception("MY ERROR: Invalid digrams (check if pairs are the same)")

        return output

    @staticmethod
    def dictionary_attack(text, words, decrypt_function = lambda t, k: PlayfairUtil.decrypt_matrix(t, k), create_key_function = lambda x: PlayfairUtil.key_as_matrix(x), value_function = lambda x: Evaluations.digraph_score(x, "X"), display_threshold=200):

        key, output = dictionary_attack(
            text,
            words,
            decrypt_function=decrypt_function,
            create_key_function=create_key_function,
            value_function=value_function,
            display_threshold=display_threshold
        )
        return key, output



