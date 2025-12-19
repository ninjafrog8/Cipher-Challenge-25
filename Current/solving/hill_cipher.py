
import numpy as np

from Util.New.text_util import to_plaintext
from Util.Original.text_util import letter_as_alphabet_index, get_alphabet, plaintext


class HillCipher:

    @staticmethod
    def as_trigraphs_matrix(text):
        text = [[letter_as_alphabet_index(c) for c in text[i:i + 3]] for i in range(0, len(text), 3)]
        return text

    @staticmethod
    def np_trigraphs_to_text(inp):
        a = get_alphabet()

        print(inp)

        text = "".join(["".join([a[c] for c in x]) for x in inp])
        return text
    def __init__(self, encrypted):
        self.encrypted = plaintext(encrypted)
        self.trigraphs = HillCipher.as_trigraphs_matrix(self.encrypted)



    def decrypt(self, key):
        # print(self.trigraphs)

        det = int(np.round(np.linalg.det(key)))
        det_inv = pow(det, -1, 26)  # Python 3.8+ modular inverse

        # 2. Find the adjugate matrix
        # Adjugate = det * inverse
        inv_key_raw = np.linalg.inv(key)
        adjugate = np.round(det * inv_key_raw).astype(int)

        # 3. inv_key = (det_inv * adjugate) % 26
        inv_key = (det_inv * adjugate) % 26
        inv_key = inv_key.astype(int)

        print(inv_key)

        dot = []
        for t in self.trigraphs:

            dot.append(np.dot(inv_key, t))

        # print(dot)

        modded = [np.mod(d, 26) for d in dot]

        text = HillCipher.np_trigraphs_to_text(modded)
        return text

    def encrypt(self, key):
        # print(self.trigraphs)

        dot = []
        for t in self.trigraphs:
            dot.append(np.dot(key, t))

        # print(dot)

        modded =  [np.mod(d, 26) for d in dot]

        text = HillCipher.np_trigraphs_to_text(modded)
        return text