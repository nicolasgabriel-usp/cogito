import os
import pandas as pd
import plotly.graph_objects as go

def criar_grafico_petroleo():
    # Carregar dados
    url = "https://docs.google.com/spreadsheets/d/1JYWjuUit_mxsB-Ah57xfyuuDxWkASgDTUwc0Mx3fxHE/gviz/tq?tqx=out:csv"
    df = pd.read_csv(url)
    df['Data'] = pd.to_datetime(df['Data'])

    # Criar gráfico
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df['Data'], y=df['PETR4.SA'],
        mode='lines',
        name='PETR4.SA',
        line=dict(color='blue')
    ))

    fig.update_layout(
        title='Preço de Fechamento PETR4.SA',
        xaxis_title='Data',
        yaxis_title='Preço (R$)',
        template='plotly_white',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=0, r=0, t=30, b=0),
        showlegend=True
    )

    return fig

def salvar_grafico(fig):
    caminho = os.path.join(os.path.dirname(__file__), "grafico_petroleo.html")
    fig.write_html(caminho, full_html=True, config={'displayModeBar': False})
    print(f"Gráfico salvo em: {caminho}")

if __name__ == "__main__":
    grafico = criar_grafico_petroleo()
    salvar_grafico(grafico)
