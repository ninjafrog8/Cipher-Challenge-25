from Current.solving.hill_cipher import HillCipher

# text = read_plain("Current/10a.txt")
encrypted = "POH FIN"
decrypted = "ACT CAT"

key = [
    [6, 24, 1,],
    [13, 16, 10],
    [20, 17, 15]
]

hill = HillCipher(encrypted)

# print(HillCipher.as_trigraphs_matrix(text))

print(hill.decrypt(key))
# print(hill.encrypt(key))