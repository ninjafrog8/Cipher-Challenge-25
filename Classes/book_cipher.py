
def search_compound_words(words, max_size):

    for i, word in enumerate(words):
        for j in range(0, min(len(words) - i - 1, max_size)):
            this_word = "".join(words[i:i + j])

            yield this_word

