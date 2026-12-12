# Exercício 3 - Produtividade por máquina
from pathlib import Path

import pandas as pd
import plotly.express as px

CAMINHO = Path(__file__).resolve().parent.parent / "usinagem.csv"

df = pd.read_csv(CAMINHO)

# Mostrar todas as colunas no terminal, sem cortar com "..."
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# Total de peças produzidas por máquina CNC
producao_maquina = df.groupby("maquina")["pecas_produzidas"].sum().reset_index()
print("=== Peças produzidas por máquina ===")
print(producao_maquina)

# Gráfico de barras com uma cor para cada máquina e o valor em cima das barras
fig = px.bar(
    producao_maquina,
    x="maquina",
    y="pecas_produzidas",
    color="maquina",
    text="pecas_produzidas",
    title="Total de peças produzidas por máquina CNC",
    labels={"maquina": "Máquina", "pecas_produzidas": "Peças produzidas"},
)
fig.update_traces(textposition="outside")
fig.show()

# Questão: qual máquina apresentou a maior produção total?
maior = producao_maquina.loc[producao_maquina["pecas_produzidas"].idxmax()]
print(
    f"\nA máquina com maior produção total foi a {maior['maquina']}, "
    f"com {maior['pecas_produzidas']} peças."
)
