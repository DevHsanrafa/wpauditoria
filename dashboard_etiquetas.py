
import pandas as pd
import requests
from bs4 import BeautifulSoup
import plotly.express as px
from dash import Dash, dcc, html, dash_table
from dash.dependencies import Input, Output

# === CONFIGURACIÓN ===
archivo_csv = "pages-advanced.csv"  # Debe tener columna 'URL'

# === LEER INVENTARIO ===
df_urls = pd.read_csv(archivo_csv)

# === EXTRAER ETIQUETAS Y CONTENIDO ===
registros = []
for url in df_urls['URL']:
    try:
        resp = requests.get(url, timeout=10)
        soup = BeautifulSoup(resp.text, 'html.parser')
        for tag in soup.find_all():
            etiqueta = tag.name
            contenido = tag.get_text(strip=True)
            if contenido:
                registros.append({'URL': url, 'Etiqueta': etiqueta, 'Contenido': contenido})
    except Exception as e:
        registros.append({'URL': url, 'Etiqueta': 'ERROR', 'Contenido': str(e)})

inventario_detalle = pd.DataFrame(registros)

# === DASHBOARD ===
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Dashboard de Etiquetas HTML por Página", style={'textAlign':'center'}),
    html.Div([
        html.Label("Filtrar por etiqueta:"),
        dcc.Dropdown(id='filtro-etiqueta',
                     options=[{'label': e, 'value': e} for e in sorted(inventario_detalle['Etiqueta'].unique())],
                     value=None,
                     multi=False,
                     placeholder="Selecciona una etiqueta"),
        html.Label("Buscar texto:"),
        dcc.Input(id='filtro-texto', type='text', placeholder='Escribe texto a buscar')
    ], style={'width':'50%','margin':'auto','display':'flex','flexDirection':'column','gap':'10px'}),
    html.Br(),
    dash_table.DataTable(id='tabla',
                         columns=[{"name": i, "id": i} for i in inventario_detalle.columns],
                         page_size=10,
                         style_table={'overflowX':'auto'}),
    html.Br(),
    html.Div([
        dcc.Graph(id='grafico-frecuencia')
    ])
])

@app.callback(
    [Output('tabla','data'),
     Output('grafico-frecuencia','figure')],
    [Input('filtro-etiqueta','value'),
     Input('filtro-texto','value')]
)
def actualizar_dashboard(filtro_etiqueta, filtro_texto):
    dff = inventario_detalle.copy()
    if filtro_etiqueta:
        dff = dff[dff['Etiqueta']==filtro_etiqueta]
    if filtro_texto:
        dff = dff[dff['Contenido'].str.contains(filtro_texto, case=False, na=False)]

    freq = dff['Etiqueta'].value_counts().reset_index()
    freq.columns = ['Etiqueta','Cantidad']
    fig = px.bar(freq, x='Etiqueta', y='Cantidad', title='Frecuencia de etiquetas filtradas',
                 color='Etiqueta', color_discrete_sequence=px.colors.qualitative.Set2)

    return dff.to_dict('records'), fig

if __name__ == '__main__':
    app.run(debug=True)
