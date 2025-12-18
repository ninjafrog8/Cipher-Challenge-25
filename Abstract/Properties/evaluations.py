from Abstract.Properties.properties import ENGLISH_DIGRAPH_FREQUENCY
from Abstract.Properties.property_util import Property
from Util.Original.text_util import plaintext


class Evaluations:

    #t todo - really needs to be improved (probably also move scoring functions from other classes)
    @staticmethod
    def digraph_score(text, remove_char=""):  # this is a bit dumb (todo should be based on length)
        text = plaintext(text).replace(remove_char, "")

        score = 0

        for pair, frequency in list(ENGLISH_DIGRAPH_FREQUENCY.items()):
            count = text.count(pair)
            score += count * frequency

        return score

    DIGRAPH_SCORE = Property("DIGRAPH SCORE", digraph_score)
