
import plotly.express as px

import plotly.graph_objects as go

from Abstract.FrequencyAnalysis.FrequencyAnalysis import compare_frequencies
from Abstract.Properties.properties import Properties, ENGLISH_LETTER_FREQUENCY
from Abstract.Properties.property_util import Property
from Abstract.samples import Samples
from Classes.Vigenere.vigenere_decoder import VigenereDecoder
from Util.Original.print_util import printd
from Util.Original.text_util import get_alphabet

from dash import Dash, html

from dash import Dash, html, dcc
import dash_ag_grid as dag
import pandas as pd
import plotly.express as px

def rou(val):
    return round(val, 2)
class DataRep:

    def __init__(self, encrypted):

        self.app = Dash()

        self.text_init(encrypted)

        self.app.layout = [html.Div(children='Cipher Challenge')]
        self.create_layout()

        self.run()

    def text_init(self, encrypted):

        self.encrypted_text = encrypted

        self.letter_freq : dict = Properties.LETTER_FREQUENCY.calculate(encrypted)

        self.compare_freq = compare_frequencies(self.letter_freq, ENGLISH_LETTER_FREQUENCY)

        self.ordered_samples = [self.encrypted_text, Samples.ENGLISH, Samples.VIGENERE_SAMPLE, Samples.PLAYFAIR_SAMPLE, Samples.RANDOM_SAMPLE]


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
        self.substitution_plot()
        self.plot_using_property("IOC", Properties.IOC)

        self.polyalphabetic_period()

    def add_figure(self, fig):
        self.app.layout.append(dcc.Graph(figure=fig))
        
    @staticmethod
    def barchart(categories_x, y1, y2, title, name1 = "English", name2 = "Text"):
        fig = go.Figure()

        fig.add_trace(go.Bar(
            x=categories_x,
            y=y1,
            name=name1,
            marker_color='indianred',
            text=y1
        ))

        fig.add_trace(go.Bar(
            x=categories_x,
            y=y2,
            name=name2,
            marker_color='lightsalmon',
            text=y2
        ))

        fig.update_layout(barmode='group', title=title)
        fig.update_traces(textangle=0, textposition='outside', textfont_size=20)
        return fig
    
    @staticmethod
    def all_samples_barchart(categories_x, encrypted, english, vigenere, playfair, random, title, ):
        fig = go.Figure()

        fig.add_trace(go.Bar(
            x=categories_x,
            y=encrypted,
            name='Your text',
            marker_color='lightsalmon',
            text=encrypted
        ))

        fig.add_trace(go.Bar(
            x=categories_x,
            y=english,
            name='English',
            marker_color='indianred',
            text=english
        ))

        fig.add_trace(go.Bar(
            x=categories_x,
            y=vigenere,
            name='Vigenere Sample',
            marker_color='green',
            text=vigenere
        ))


        fig.add_trace(go.Bar(
            x=categories_x,
            y=playfair,
            name='Playfair Sample',
            marker_color='blue',
            text=playfair
        ))

        fig.add_trace(go.Bar(
            x=categories_x,
            y=random,
            name='Random Sample',
            marker_color='black',
            text=random
        ))

        fig.update_layout(barmode='group', title=title)
        fig.update_traces(textangle=0, textposition='outside', textfont_size=20)
        return fig
    
    def substitution_plot(self):

        letters = get_alphabet()

        y1 = [rou(ENGLISH_LETTER_FREQUENCY[c]) for c in letters]
        y2 = [rou(self.letter_freq[c]) for c in letters]

        fig1 = DataRep.barchart(letters, y1, y2, "Letter Frequency by letter")

        self.add_figure(fig1)

        # printd(self.compare_freq)

        value_pairs = [(self.letter_freq[key], rou(self.letter_freq[key] - value["match_diff"])) for key, value in self.compare_freq.items()]
        self.add_figure(
            DataRep.barchart([f"{x}th" for x in range(1, 27)], [b for a, b in value_pairs], [a for a, b in value_pairs], "Letter frequency in order"
                     ))
    def polyalphabetic_period(self):
        range_ = [x for x in range(1, 30)]
        self.add_figure(DataRep.barchart(
            range_,
            [VigenereDecoder.default(self.encrypted_text).try_key_length_ioc(p) for p in range_],
            [VigenereDecoder.default(Samples.VIGENERE_SAMPLE).try_key_length_ioc(p) for p in range_],
            "Average IOC at periods",
            "Input", "Vigenere Sample"
        ))

        # todo use "barchart" func, show the AVERAGE IOC or frequency distribution when grouped by 'keylength value' - compare results with a vigenere samples



    def plot_using_property(self, title, property : Property):
        my, eng, vig, play, rand = [[rou(property.calculate(x))] for x in self.ordered_samples]

        f = DataRep.all_samples_barchart(
            [title],
            my, eng, vig, play, rand,
            title
        )
        self.add_figure(f)


    @staticmethod #todo maybe sources should be a list
    def plot_element_by_frequency(unique_items, source, title):

        fig = go.Figure()

        data = [source.count(x) for x in unique_items]

        # for i in range(len(source)):
        fig.add_trace(go.Bar(
            x=unique_items,
            y=data,
            # name='',
            marker_color='indianred',
            text=data
        ))

        fig.update_layout(barmode='group', title=title)
        fig.update_traces(textangle=0, textposition='outside', textfont_size=20)
        return fig

    @staticmethod #todo maybe sources should be a list
    def plot_elements_by_frequency(unique_items, sources, labels, title):

        fig = go.Figure()

        datas = [[source.count(x) for x in unique_items] for source in sources]

        colors = px.colors.qualitative.Plotly[:len(sources)]

        for i in range(len(sources)):
            data = datas[i]
            label = labels[i]
            color = colors[i]

            fig.add_trace(go.Bar(
                x=unique_items,
                y=data,
                name=label,
                marker_color=color,
                text=data
            ))

        fig.update_layout(barmode='group', title=title)
        fig.update_traces(textangle=0, textposition='outside', textfont_size=20)
        return fig

