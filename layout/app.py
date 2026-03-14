# Run this app with `python app.py` and
# visit http://127.0.0.1:8050/ in your web browser.


from dash import Dash, html, dcc
import plotly.express as px
import pandas as pd

app = Dash()

colors = {
    'background': '#111111',
    'paper_background': "#5A3939",
    'text': '#7FDBFF'
}


df = pd.DataFrame({
    "Fruit": ["Apples", "Oranges", "Bananas", "Apples", "Oranges", "Bananas"],
    "Amount": [4, 1, 2, 2, 4, 5],
    "City": ["SF", "SF", "SF", "Montreal", "Montreal", "Montreal"]
})

fig = px.bar(df, x="Fruit", y="Amount", color="City", barmode="group")

fig.update_layout(
    plot_bgcolor=colors['background'],
    paper_bgcolor=colors['paper_background'],
    font_color=colors['text']
)


app.layout = html.Div(
    
    style={'backgroundColor': colors['background']}, 
    children=[

    # Titre h1 : <h1>Hello Dash</h1>
    html.H1(
        children='Hello Dash',
        style={
            'textAlign': 'center',
            'color': colors['text']
        }
    ),

    # texte
    html.Div(children='Dash: A web application framework for your data.', 
             style={
                'textAlign': 'center',
                'color': colors['text']
                }),

    # graphique
    dcc.Graph(
        id='example-graph',
        figure=fig
    )
    ]
)

if __name__ == '__main__':
    # dev_tools_hot_reload=False pour éviter le rechargement automatique de l'application à chaque modification du code
    # app.run(debug=True, dev_tools_hot_reload=False)
    app.run(debug=True)
