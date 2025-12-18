from Abstract.FrequencyAnalysis.FrequencyAnalysis import letter_frequency_proportional

from Util.Original.file_util import read_plain


class Samples:

    ENGLISH = read_plain("Abstract/Identifier/Samples/this_english.txt")
    PLAYFAIR_SAMPLE = read_plain("Abstract/Identifier/Samples/playfair.txt")
    VIGENERE_SAMPLE = read_plain("Abstract/Identifier/Samples/vigenere.txt")
    RANDOM_SAMPLE = read_plain("Abstract/Identifier/Samples/random_string.txt")

