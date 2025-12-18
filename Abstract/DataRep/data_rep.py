
import plotly.express as px

import plotly.graph_objects as go

from Abstract.Properties.properties import Properties, ENGLISH_LETTER_FREQUENCY
from Util.Original.text_util import get_alphabet


class DataRep:

    def __init__(self, encrypted):
        self.encrypted_text = encrypted

        self.letter_freq : dict = Properties.LETTER_FREQUENCY.calculate(encrypted)

    def substitution_plot(self):
        letters = get_alphabet()

        fig = go.Figure()
        y1 = [round(ENGLISH_LETTER_FREQUENCY[c], 2) for c in letters]

        fig.add_trace(go.Bar(
            x=letters,
            y=y1,
            name='English',
            marker_color='indianred',
            text=y1
        ))

        y2 = [round(self.letter_freq[c], 2) for c in letters]

        fig.add_trace(go.Bar(
            x=letters,
            y=y2,
            name='Text',
            marker_color='lightsalmon',
            text=y2
        ))

        # Here we modify the tickangle of the xaxis, resulting in rotated labels.
        fig.update_layout(barmode='group', xaxis_tickangle=-45)
        fig.show()