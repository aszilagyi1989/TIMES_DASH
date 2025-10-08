from dash import Dash, html, dcc, callback, Input, Output
import dash_bootstrap_components as dbc
import pandas as pd
import geopandas as gpd
from datetime import date
import plotly.express as px

Attributes = pd.read_csv('https://github.com/aszilagyi1989/Shiny_CSV/raw/refs/heads/main/TIMEA_Mutatok_2024.csv', sep = ';')

#Megye
Counties = gpd.read_file('https://github.com/aszilagyi1989/Shiny_CSV/raw/refs/heads/main/JSon/megye_pbi.shp')
Counties = Counties[['Megyenév', 'geometry', 'Shape_Leng', 'Shape_Area']]
Counties['Megyenév'] = Counties['Megyenév'].replace(['Csongrád'], 'Csongrád-Csanád')
  
ValuesCounties = pd.read_csv('https://github.com/aszilagyi1989/Shiny_CSV/raw/refs/heads/main/TIMEA_Megyek_2024.csv', sep = ';')
ValuesCounties['NEV'] = ValuesCounties['NEV'].str.replace(r' vármegye', '', regex = True)
  
Counties = pd.merge(Counties, ValuesCounties, how = 'left', left_on = 'Megyenév', right_on = 'NEV')
Counties = pd.merge(Counties, Attributes, how = 'left', left_on = 'M_KOD', right_on = 'MUTATO_KOD')
Counties = Counties[['Megyenév', 'VALUE', 'geometry', 'M_KOD', 'MUTATO_FOCSOP_MEGNEV', 'MUTATO_MEGNEV', 'VON_IDO', 'Shape_Leng', 'Shape_Area']]
Counties['VALUE'] = Counties['VALUE'].str.replace(',', '.')
Counties['VALUE'] = Counties.VALUE.astype(float)
Counties['size'] = 10

#Város
Cities = gpd.read_file('https://github.com/aszilagyi1989/Shiny_CSV/raw/refs/heads/main/JSon/telepules_BP_egesz.shp')
Cities = Cities[['NAME', 'geometry']]
  
ValuesCities = pd.read_csv("https://github.com/aszilagyi1989/Shiny_CSV/raw/refs/heads/main/TIMEA_Varosok_2024.csv", sep = ";")
  
Cities = pd.merge(Cities, ValuesCities, how = 'left', left_on = 'NAME', right_on = 'NEV')
Cities = pd.merge(Cities, Attributes, how = 'left', left_on = 'M_KOD', right_on = 'MUTATO_KOD')
Cities = Cities[['NAME', 'VALUE', 'geometry', 'M_KOD', 'MUTATO_FOCSOP_MEGNEV', 'MUTATO_MEGNEV', 'VON_IDO']]
Cities['VALUE'] = Cities['VALUE'].str.replace(',', '.')
Cities['VALUE'] = Cities.VALUE.astype(float)

#Régió
Regions = gpd.read_file('https://github.com/aszilagyi1989/Shiny_CSV/raw/refs/heads/main/JSon/regio.shp')
Regions = Regions[['Régió_ne', 'geometry', 'Shape_Leng', 'Shape_Area']]
  
ValuesRegions = pd.read_csv("https://github.com/aszilagyi1989/Shiny_CSV/raw/refs/heads/main/TIMEA_Regiok.csv", sep = ";")
ValuesRegions['NEV'] = ValuesRegions['NEV'].str.replace(' (Budapest)', '')
ValuesRegions['NEV'] = ValuesRegions['NEV'].str.replace(' (Bács-Kiskun, Békés, Csongrád)', '')
ValuesRegions['NEV'] = ValuesRegions['NEV'].str.replace(' (Bács-Kiskun, Békés, Csongrád-Csanád)', '')
ValuesRegions['NEV'] = ValuesRegions['NEV'].str.replace(' (Baranya, Somogy, Tolna)', '')
ValuesRegions['NEV'] = ValuesRegions['NEV'].str.replace(' (Hajdú-Bihar, Jász-Nagykun-Szolnok, Szabolcs-Szatmár-Bereg)', '')
ValuesRegions['NEV'] = ValuesRegions['NEV'].str.replace(' (Borsod-Abaúj-Zemplén, Heves, Nógrád)', '')
ValuesRegions['NEV'] = ValuesRegions['NEV'].str.replace(' (Fejér, Komárom-Esztergom, Veszprém)', '')
ValuesRegions['NEV'] = ValuesRegions['NEV'].str.replace(' (Győr-Moson-Sopron, Vas, Zala)', '')
ValuesRegions['NEV'] = ValuesRegions['NEV'].str.replace(' (Pest)', '')
  
Regions = pd.merge(Regions, ValuesRegions, how = 'left', left_on = 'Régió_ne', right_on = 'NEV')
Regions = pd.merge(Regions, Attributes, how = 'left', left_on = 'M_KOD', right_on = 'MUTATO_KOD')
Regions = Regions[['Régió_ne', 'VALUE', 'geometry', 'M_KOD', 'MUTATO_FOCSOP_MEGNEV', 'MUTATO_MEGNEV', 'VON_IDO', 'Shape_Leng', 'Shape_Area']]
Regions['VALUE'] = Regions['VALUE'].str.replace(',', '.')
Regions['VALUE'] = Regions.VALUE.astype(float)
Regions['size'] = 10

#Járás
Jaras = gpd.read_file('https://github.com/aszilagyi1989/Shiny_CSV/raw/refs/heads/main/JSon/jaras_pbi_BP_egesz.shp')
Jaras = Jaras[['jaras', 'geometry', 'Shape_Leng', 'Shape_Area']]
  
ValuesJaras = pd.read_csv("https://github.com/aszilagyi1989/Shiny_CSV/raw/refs/heads/main/TIMEA_Jarasok.csv", sep = ";")
ValuesJaras['NEV'] = ValuesJaras['NEV'].str.replace(' járás', '')
ValuesJaras['NEV'] = ValuesJaras['NEV'].str.replace('Nyíregyházai', 'Nyíregyházi')
ValuesJaras['NEV'] = ValuesJaras['NEV'].str.replace('Budapest, illetve fiktív területi egység', 'Budapesti')

Jaras = pd.merge(Jaras, ValuesJaras, how = 'left', left_on = 'jaras', right_on = 'NEV')
Jaras = pd.merge(Jaras, Attributes, how = 'left', left_on = 'M_KOD', right_on = 'MUTATO_KOD')
Jaras = Jaras[['jaras', 'VALUE', 'geometry', 'M_KOD', 'MUTATO_FOCSOP_MEGNEV', 'MUTATO_MEGNEV', 'VON_IDO', 'Shape_Leng', 'Shape_Area']]
Jaras['VALUE'] = Jaras['VALUE'].str.replace(',', '.')
Jaras['VALUE'] = Jaras.VALUE.astype(float)
Jaras['size'] = 10

external_stylesheets = [dbc.themes.CERULEAN]
app = Dash(__name__, external_stylesheets = external_stylesheets)

server = app.server

SIDEBAR_STYLE = {
    'position': 'fixed',
    'top': 0,
    'left': 0,
    'bottom': 0,
    'width': '25%', # 16rem
    # 'padding': '2rem 1rem',
    'background-color': '#f8f9fa',
}

CONTENT_STYLE = {
    'margin-left': '25%', # 18rem
    # 'margin-right': '2rem',
    # 'padding': '2rem 1rem',
    'background-image': 'linear-gradient(white, #FFFF8F)', 
    # 'width': '100%', 
    # 'height': '100%'
}

sidebar = html.Div(
    [
      html.Div(children = 'Adatlekérdező', className = 'text-primary text-center fs-3'),
      # dcc.Dropdown(Counties['VON_IDO'].unique(), Counties['VON_IDO'].unique()[0], id = 'year', clearable = False),
      dcc.Dropdown(options = {}, id = 'year', clearable = False),
      dcc.Dropdown(options = {}, id = 'maingroup', clearable = False),
      dcc.Dropdown(options = {}, id = 'attribute', clearable = False),
      # dcc.RangeSlider(min = {}, max = {}, id = 'slider'),
      dcc.Dropdown(options = {}, id = 'countynames', multi = True),
      # dcc.Dropdown(Counties['Megyenév'].unique(), Counties['Megyenév'].unique(), id = 'countynames', clearable = False, multi = True),
      
    ],
    style = SIDEBAR_STYLE,
)

content = html.Div(style = CONTENT_STYLE, children = [ 
  dbc.Container([
    dbc.Row([
          html.Div(children = 'Térképes Interaktív Megjelenítő Alkalmazás', className = 'text-primary text-center fs-3'),
    ]),
    dbc.Tabs([
      dcc.Tab(label = 'Megye', children = [
        dcc.Graph(figure = {}, id = 'Diagram', style = {'height': '90vh'}),
      ]),
      dcc.Tab(label = 'Település', children = [
        dcc.Graph(figure = {}, id = 'Diagram2', style = {'height': '90vh'}),
      ]),
      dcc.Tab(label = 'Járás', children = [
        dcc.Graph(figure = {}, id = 'Diagram3', style = {'height': '90vh'}),
      ]),
      dcc.Tab(label = 'Régió', children = [
        dcc.Graph(figure = {}, id = 'Diagram4', style = {'height': '90vh'}),
      ])
    ], id = 'tabs')
  ]) # , fluid = True
])

app.layout = html.Div([sidebar, content])


@callback(
  Output(component_id = 'year', component_property = 'options'),
  Output(component_id = 'year', component_property = 'value'),
  Input(component_id = 'tabs', component_property = 'active_tab'),
)
def update_maingroup(actual_tab):

  if actual_tab == 'tab-0':
    selection = Counties['VON_IDO'].unique()
  elif actual_tab == 'tab-1':
    selection = Cities['VON_IDO'].unique()
  elif actual_tab == 'tab-2':
    selection = Jaras['VON_IDO'].unique()
  elif actual_tab == 'tab-3':
    selection = Regions['VON_IDO'].unique()
  
  
  
  return [{'label': i, 'value': i} for i in selection], selection[0]


@callback(
  Output(component_id = 'countynames', component_property = 'options'),
  Output(component_id = 'countynames', component_property = 'value'),
  Input(component_id = 'tabs', component_property = 'active_tab'),
)
def update_maingroup(actual_tab):

  if actual_tab == 'tab-0':
    selection = Counties['Megyenév'].unique()
  elif actual_tab == 'tab-1':
    selection = Cities['NAME'].unique()
  elif actual_tab == 'tab-2':
    selection = Jaras['jaras'].unique()
  elif actual_tab == 'tab-3':
    selection = Regions['Régió_ne'].unique()
  
  return [{'label': i, 'value': i} for i in selection], selection


@callback(
  Output(component_id = 'maingroup', component_property = 'options'),
  Output(component_id = 'maingroup', component_property = 'value'),
  Input(component_id = 'year', component_property = 'value'),
  Input(component_id = 'tabs', component_property = 'active_tab'),
)
def update_maingroup(col_chosen, actual_tab):
  
  if actual_tab == 'tab-0':
    selection = Counties[(Counties['VON_IDO'] == col_chosen)]
    selection = selection['MUTATO_FOCSOP_MEGNEV'].unique()
  elif actual_tab == 'tab-1':
    selection = Cities[(Cities['VON_IDO'] == col_chosen)]
    selection = selection['MUTATO_FOCSOP_MEGNEV'].unique()
  elif actual_tab == 'tab-2':
    selection = Jaras[(Jaras['VON_IDO'] == col_chosen)]
    selection = selection['MUTATO_FOCSOP_MEGNEV'].unique()
  elif actual_tab == 'tab-3':
    selection = Regions[(Regions['VON_IDO'] == col_chosen)]
    selection = selection['MUTATO_FOCSOP_MEGNEV'].unique()
  
  return [{'label': i, 'value': i} for i in selection], selection[0]


@callback(
  Output(component_id = 'attribute', component_property = 'options'),
  Output(component_id = 'attribute', component_property = 'value'),
  Input(component_id = 'year', component_property = 'value'),
  Input(component_id = 'maingroup', component_property = 'value'),
  Input(component_id = 'tabs', component_property = 'active_tab'),
)
def update_attribute(col_chosen, col_chosen2, actual_tab):

  if actual_tab == 'tab-0':
    selection = Counties[(Counties['MUTATO_FOCSOP_MEGNEV'] == col_chosen2) & (Counties['VON_IDO'] == col_chosen)]
    selection = selection['MUTATO_MEGNEV'].unique()
  elif actual_tab == 'tab-1':
    selection = Cities[(Cities['MUTATO_FOCSOP_MEGNEV'] == col_chosen2) & (Cities['VON_IDO'] == col_chosen)]
    selection = selection['MUTATO_MEGNEV'].unique()
  elif actual_tab == 'tab-2':
    selection = Jaras[(Jaras['MUTATO_FOCSOP_MEGNEV'] == col_chosen2) & (Jaras['VON_IDO'] == col_chosen)]
    selection = selection['MUTATO_MEGNEV'].unique()
  elif actual_tab == 'tab-3':
    selection = Regions[(Regions['MUTATO_FOCSOP_MEGNEV'] == col_chosen2) & (Regions['VON_IDO'] == col_chosen)]
    selection = selection['MUTATO_MEGNEV'].unique()
  
  return [{'label': i, 'value': i} for i in selection], selection[0]


@callback(
  Output(component_id = 'Diagram', component_property = 'figure'),
  Output(component_id = 'Diagram2', component_property = 'figure'),
  Output(component_id = 'Diagram3', component_property = 'figure'),
  Output(component_id = 'Diagram4', component_property = 'figure'),
  Input(component_id = 'year', component_property = 'value'),
  Input(component_id = 'maingroup', component_property = 'value'),
  Input(component_id = 'attribute', component_property = 'value'),
  Input(component_id = 'countynames', component_property = 'value'),
  Input(component_id = 'tabs', component_property = 'active_tab'),
)
def update_maingroup(col_chosen, col_chosen2, col_chosen3, col_chosen4, actual_tab):
  print(actual_tab)
  if isinstance(col_chosen4, str):
    col_chosen4 = [col_chosen4]
  
  if actual_tab == 'tab-0':
    Selection = Counties[(Counties['MUTATO_MEGNEV'] == col_chosen3) & (Counties['VON_IDO'] == col_chosen) & (Counties['Megyenév'].isin(col_chosen4))]
  elif actual_tab == 'tab-1':
    Selection = Cities[(Cities['MUTATO_MEGNEV'] == col_chosen3) & (Cities['VON_IDO'] == col_chosen) & (Cities['NAME'].isin(col_chosen4))]
  elif actual_tab == 'tab-2':
    Selection = Jaras[(Jaras['MUTATO_MEGNEV'] == col_chosen3) & (Jaras['VON_IDO'] == col_chosen) & (Jaras['jaras'].isin(col_chosen4))]
  elif actual_tab == 'tab-3':
    Selection = Regions[(Regions['MUTATO_MEGNEV'] == col_chosen3) & (Regions['VON_IDO'] == col_chosen) & (Regions['Régió_ne'].isin(col_chosen4))]
  
  Selection.crs = 'EPSG:23700'
  
  if actual_tab == 'tab-0':
    Selection['centroid'] = Selection.centroid.to_crs('EPSG:4326')
  else:
    Selection['centroid'] = Selection.centroid
      
  Selection['lat'] = Selection['centroid'].y
  Selection['lon'] = Selection['centroid'].x
  
  if actual_tab == 'tab-0':
    fig = px.scatter_map(Selection,
                         lat = 'lat',
                         lon = 'lon',
                         size = 'size', # size = 'VALUE', # Adjust for larger circles if desired
                         color = 'VALUE',
                         hover_name = 'Megyenév',
                         zoom = 6,
                         )
                         
    return fig, None, None, None
  
  elif actual_tab == 'tab-1':
    fig = px.scatter_map(Selection,
                         lat = 'lat',
                         lon = 'lon',
                         size = 'VALUE', # Adjust for larger circles if desired
                         color = 'VALUE',
                         hover_name = 'NAME',
                         zoom = 6,
                         )
                         
    return  None, fig, None, None
  
  elif actual_tab == 'tab-2':
    fig = px.scatter_map(Selection,
                         lat = 'lat',
                         lon = 'lon',
                         size = 'size', # size = 'VALUE', # Adjust for larger circles if desired
                         color = 'VALUE',
                         hover_name = 'jaras',
                         zoom = 6,
                         )
                         
    return  None, None, fig, None
  
  elif actual_tab == 'tab-3':
    fig = px.scatter_map(Selection,
                         lat = 'lat',
                         lon = 'lon',
                         size = 'size', # size = 'VALUE', # Adjust for larger circles if desired
                         color = 'VALUE',
                         hover_name = 'Régió_ne',
                         zoom = 6,
                         )
                         
    return  None, None, None, fig
  
  return  None, None, None, None


if __name__ == '__main__':
  app.run(debug = True)
