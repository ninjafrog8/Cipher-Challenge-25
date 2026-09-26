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

        # num_groups = self.challenge.groups_by_num()
        #
        # def f(g):
        #     p = letter_frequency_proportional(g)
        #     return [p[c] for c in letters]
        #
        # fig1 = self.by_group(letters, [f("".join(g)) for g in num_groups], "Letter Frequency by groups with leading number")

        # self.add_figure(fig1)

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

        pairs_a, pairs_b = [[quad[i:i+2] for quad in self.challenge.quads] for i in (0, 2)]

        self.add_figure(DataRep.plot_elements_by_frequency(sorted(set(pairs_a).union(set(pairs_b))), (pairs_a, pairs_b), [ "Cards A", "Cards B"], "Card frequency at position" ))

        ranks_pos = [[x[0] for x in pair] for pair in (pairs_a, pairs_b)]
        suits_pos = [[x[1] for x in pair] for pair in (pairs_a, pairs_b)]
        self.add_figure(DataRep.plot_elements_by_frequency(sorted(set(ranks_pos[0]).union(set(ranks_pos[1]))), ranks_pos, [ 'Ranks A', 'Ranks B'], "Rank frequency at card pairs" ))
        self.add_figure(DataRep.plot_elements_by_frequency(sorted(set(suits_pos[0]).union(set(suits_pos[1]))), suits_pos, [ 'Ranks A', 'Ranks B'], "Suit frequency at card pairs" ))

        # ranks_pile = [[[x[0] for x in pair] for pair in pile] for pile in elements_to_groups(self.challenge.pairs, 4)]
        # suits_pile = [[pair[1] for pair in pile] for pile in elements_to_groups(self.challenge.pairs, 4)]

        piles = elements_to_groups(self.challenge.pairs, 4)

        # print(piles)

        ranks_pile = [[pile[i][0] for pile in piles if len(pile) == 4] for i in range(4)]
        suits_pile = [[pile[i][1] for pile in piles if len(pile) == 4] for i in range(4)]

        unique_ranks = sorted(set(sum(ranks_pile, [])))
        unique_suits = sorted(set(sum(suits_pile, [])))

        self.add_figure(DataRep.plot_elements_by_frequency(unique_ranks, ranks_pile, ['A', 'B', 'C', 'D'], "Rank frequency at pile position" ))
        self.add_figure(DataRep.plot_elements_by_frequency(unique_suits, suits_pile, ['A', 'B', 'C', 'D'], "Suit frequency at pile position" ))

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