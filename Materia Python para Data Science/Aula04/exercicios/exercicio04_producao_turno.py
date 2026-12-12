# Exercício 4 - Análise da produção por turno
from pathlib import Path

import pandas as pd
import plotly.express as px

CAMINHO = Path(__file__).resolve().parent.parent / "usinagem.csv"

df = pd.read_csv(CAMINHO)

# Mostrar todas as colunas no terminal, sem cortar com "..."
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# Peças produzidas e defeituosas em cada turno
por_turno = df.groupby("turno")[["pecas_produzidas", "pecas_defeituosas"]].sum()

# Nova coluna com o percentual de defeituosas de cada turno
por_turno["percentual_defeituosas"] = (
    por_turno["pecas_defeituosas"] / por_turno["pecas_produzidas"] * 100
).round(2)

por_turno = por_turno.reset_index()
print("=== Produção por turno ===")
print(por_turno)

# Gráfico de setores com a distribuição da produção por turno
fig = px.pie(
    por_turno,
    names="turno",
    values="pecas_produzidas",
    title="Distribuição da produção por turno",
)
fig.update_traces(textinfo="percent+label")
fig.show()

# Questão: qual turno apresentou a menor taxa de defeitos?
menor = por_turno.loc[por_turno["percentual_defeituosas"].idxmin()]
print(
    f"\nO turno com a menor taxa de defeitos foi o da {menor['turno']}, "
    f"com {menor['percentual_defeituosas']:.2f}% de peças defeituosas."
)
