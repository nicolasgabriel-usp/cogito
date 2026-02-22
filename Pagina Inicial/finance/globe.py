import os
import plotly.graph_objects as go
import plotly.express as px

def create_world_map():
    # Dados de países
    world_data = px.data.gapminder()
    country_codes = world_data['iso_alpha'].dropna().unique()

    # Criação do gráfico
    fig = go.Figure()

    fig.add_trace(go.Choropleth(
        locations=country_codes,
        locationmode="ISO-3",
        z=[1] * len(country_codes),
        colorscale=[[0, "#00008B"], [1, "#00008B"]],
        showscale=False,
        marker_line_color="white",
        marker_line_width=0.5
    ))

    # Configuração do mapa
    fig.update_geos(
        projection_type="orthographic",
        projection_scale=0.8,  # Aumenta o tamanho do globo
        showcoastlines=False,
        showland=True,
        showocean=True,
        oceancolor="white",
        showlakes=False,
        showrivers=False,
        showframe=False,
        bgcolor="white"
    )

    # Layout do gráfico
    fig.update_layout(
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="rgba(0,0,0,0)",  # Fundo transparente
        showlegend=False
    )

    # Remover a barra de ferramentas e marca d'água
    fig.update_layout(config={'displayModeBar': False})

    return fig

def save_and_show_map(fig):
    output_path = os.path.join(os.path.dirname(__file__), "globo_interativo.html")
    fig.write_html(output_path, full_html=True)
    print(f"Arquivo salvo em: {output_path}")

if __name__ == "__main__":
    world_map = create_world_map()
    save_and_show_map(world_map)

fig.write_html(output_path, full_html=True, config={'displayModeBar': False, 'scrollZoom': False})
