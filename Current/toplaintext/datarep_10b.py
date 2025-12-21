from Abstract.DataRep.data_rep import DataRep


import plotly.express as px

import plotly.graph_objects as go

from dash import Dash, html, dcc
import dash_ag_grid as dag
import pandas as pd
import plotly.express as px

from Abstract.FrequencyAnalysis.FrequencyAnalysis import letter_frequency_proportional
from Current.toplaintext.class_10b import *
class DataRep10b (DataRep):

    def __init__(self, encrypted):

        self.challenge : Challenge10b = encrypted

        super().__init__(encrypted)

    def text_init(self, encrypted): pass

    def create_layout(self, ):

        letters = self.challenge.letters_contained

        num_groups = self.challenge.groups_by_num()

        def f(g):
            p = letter_frequency_proportional(g)
            return [p[c] for c in letters]

        fig1 = self.by_group(letters, [f("".join(g)) for g in num_groups], "Letter Frequency by groups with leading number")

        self.add_figure(fig1)

        pairs, unique_pairs = self.challenge.get_pairs()
        self.add_figure(DataRep.plot_element_by_frequency(unique_pairs, pairs, 'Pairs by frequency'))

        # groups, unique_groups = elements_to_groups_unique(Samples.ENGLISH, 1)
        # self.add_figure(DataRep.plot_element_by_frequency(unique_groups, groups, 'Groups by frequency'))

        # r = [x for x in range(1, 32)]
        # def f(keylength):
        #     groups = [[g for i, g in enumerate(pairs) if i % keylength == k] for k in range(keylength)]
        #     return sum([self.challenge.ioc_elements(k) for k in groups]) / float(keylength)
        #
        # self.add_figure(DataRep.barchart(r, [f(a) for a in r], [], "IOC by Keylengths"))

        ranks = [x[0] for x in self.challenge.pairs]
        self.add_figure(DataRep.plot_element_by_frequency(sorted(set(ranks)), ranks, 'Rank by frequency'))

        suits = [x[1] for x in self.challenge.pairs]
        self.add_figure(DataRep.plot_element_by_frequency(sorted(set(suits)), suits, 'Suit by frequency'))

    def by_group(self, categories_x, group_data, title, ):
        fig = go.Figure()

        num_groups = [x for x in self.challenge.numbers_contained]

        colors = px.colors.qualitative.Plotly[:len(num_groups)]

        for i in range(len(num_groups)):

            fig.add_trace(go.Bar(
                x=categories_x,
                y=group_data[i],
                name=num_groups[i],
                marker_color=colors[i],
                text=group_data[i]
            ))


        fig.update_layout(barmode='group', title=title)
        fig.update_traces(textangle=0, textposition='outside', textfont_size=20)
        return fig