
import plotly.express as px

import plotly.graph_objects as go

from Abstract.Properties.properties import Properties, ENGLISH_LETTER_FREQUENCY
from Util.Original.text_util import get_alphabet

from dash import Dash, html

from dash import Dash, html, dcc
import dash_ag_grid as dag
import pandas as pd
import plotly.express as px
class DataRep:

    def __init__(self, encrypted):
        self.encrypted_text = encrypted

        self.letter_freq : dict = Properties.LETTER_FREQUENCY.calculate(encrypted)

        self.app = Dash()

        self.create_layout()
        self.run()

    def test(self):
        df = pd.read_csv('https://raw.githubusercontent.com/plotly/datasets/master/gapminder2007.csv')

        print(df)

        self.app.layout = [
            html.Div(children='My First App with Data and a Graph'),
            dag.AgGrid(
                rowData=df.to_dict('records'),
                columnDefs=[{"field": i} for i in df.columns]
            ),
            dcc.Graph(figure=px.histogram(df, x='continent', y='lifeExp', histfunc='avg'))
        ]

        self.run()

    def run(self):
        self.app.run(debug=True)

    def create_layout(self):
        self.app.layout = [html.Div(children='My First App with Data and a Graph')]

        self.substitution_plot()

    def add_figure(self, fig):
        self.app.layout.append(dcc.Graph(figure=fig))
    def substitution_plot(self):

        letters = get_alphabet()

        y1 = [round(ENGLISH_LETTER_FREQUENCY[c], 2) for c in letters]
        y2 = [round(self.letter_freq[c], 2) for c in letters]


        def barchart(x, y1, y2):
            fig = go.Figure()

            fig.add_trace(go.Bar(
                x=letters,
                y=y1,
                name='English',
                marker_color='indianred',
                text=y1
            ))


            fig.add_trace(go.Bar(
                x=letters,
                y=y2,
                name='Text',
                marker_color='lightsalmon',
                text=y2
            ))

            fig.update_layout(barmode='group')
            fig.update_traces( textangle=0, textposition='outside', textfont_size=20 )
            return fig

        fig1 = barchart(letters, y1, y2)

        

        self.add_figure(fig1)