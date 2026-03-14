from dash import Dash, html, dcc, callback, Output, Input
import dash_ag_grid as dag
import pandas as pd
import plotly.express as px

'''
    dash_ag_grid package    affiche les données dans une table Dash AG Grid table
    pandas library          lit les données à partir d'un fichier csv
    dcc                     Dash Core Components, inclus les graphs dcc.Graph
    callback                permet de créer des fonctions de rappel pour les interactions
    Output, Input           arguments pour définir les entrées et sorties des fonctions de rappel
    plotly.express library  construit des graphs interactif

'''



# Incorporate data
df = pd.read_csv('https://raw.githubusercontent.com/plotly/datasets/master/gapminder2007.csv')

# Incorporate CSS
external_stylesheets = ['https://codepen.io/chriddyp/pen/bWLwgP.css']

app = Dash()

# Dash constructor
# Détermine les composants qui seront affcihés, ici une liste.
app.layout = [

    # 1. HTML composant Div et sa prorpiété children qui affiche du texte
    html.Div(className='row', children='App - données, graph et contrôles',
            style={'textAlign': 'center', 'color': 'blue', 'fontSize': 30}
    ),

    #  ligne horizontale
    html.Hr(),

    # 2. boutons radio
    html.Div(className='row', children=[
        dcc.RadioItems(options=['pop', 'lifeExp', 'gdpPercap'], 
                       value='lifeExp', 
                       id='radio-buttons_final',
                       inline=True),
    ]),

    # 3. AG Grid component
    html.Div(className='row', children=[
        html.Div(className='six columns', children=[
            dag.AgGrid(
                rowData=df.to_dict('records'),
                # define the columns of the table, here we use the column names of the dataframe
                columnDefs=[{"field": i} for i in df.columns]
            ),
        ]),
        html.Div(className='six columns', children=[
            dcc.Graph(figure=px.histogram(df, x='continent', y='lifeExp', histfunc='avg'), id='histo-chart-final')
            ])
    ])
]

    # # 4. Graph avec id pour conecter les callback CELA EST DEPLACER AU DESSUS
    # dcc.Graph(figure=px.histogram(df, x='continent', y='lifeExp', histfunc='avg'), id='controls-and-graph')


'''
Ajouter des contrôles à l'application en utilisant la fonction de rappel (callback function) de Dash.
Ici : conecté aux boutons radio
Des id ont été assignés aux composants RadioItems et Graph
ils seront utilisés par le callback pour identifier les composants.

'''
# Add controls to build the interaction
@callback(
    # propriété figure du componsant avecl'id "controls-and-graph"
    # actuellement un dict vide (graph)
    Output(component_id='histo-chart-final', component_property='figure'),
    # propriété value du composant ayant l'id "controls-and-radio-item"
    Input(component_id='radio-buttons_final', component_property='value')
)

# col_chosen refers to the component property of the input lifeExp.
def update_graph(col_chosen):
    fig = px.histogram(df, x='continent', y=col_chosen, histfunc='avg')
    # Assigne l'histogramme à la propriété figure du dcc.Graph
    return fig



if __name__ == '__main__':
    app.run(debug=True)
