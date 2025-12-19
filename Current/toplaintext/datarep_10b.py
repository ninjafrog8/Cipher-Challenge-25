from Abstract.DataRep.data_rep import DataRep


import plotly.express as px

import plotly.graph_objects as go

from dash import Dash, html, dcc
import dash_ag_grid as dag
import pandas as pd
import plotly.express as px

from Current.toplaintext.class_10b import *
class DataRep10b (DataRep):

    def create_layout(self, ):
        pass


    @staticmethod
    def by_group(categories_x, group_data, title, ):
        fig = go.Figure()

        groups = [x for x in range(2, 9)]
        colors = px.colors.qualitative.Plotly[2:9]

        for i in range(len(groups)):

            fig.add_trace(go.Bar(
                x=categories_x,
                y=group_data[i],
                name=groups[i],
                marker_color=colors[i],
                text=group_data[i]
            ))


        fig.update_layout(barmode='group', title=title)
        fig.update_traces(textangle=0, textposition='outside', textfont_size=20)
        return fig