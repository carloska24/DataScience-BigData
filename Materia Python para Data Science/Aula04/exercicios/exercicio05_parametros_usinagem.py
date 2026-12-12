# Exercício 5 - Análise dos parâmetros de usinagem
from pathlib import Path

import pandas as pd
import plotly.express as px

CAMINHO = Path(__file__).resolve().parent.parent / "usinagem.csv"

df = pd.read_csv(CAMINHO)

# Mostrar todas as colunas no terminal, sem cortar com "..."
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# Dispersão: velocidade de rotação x temperatura de operação
# A cor por material ajuda a entender por que os pontos ficam espalhados
fig = px.scatter(
    df,
    x="rotacao_rpm",
    y="temperatura_c",
    color="material",
    hover_data=["maquina", "turno"],
    title="Velocidade de rotação x Temperatura de operação",
    labels={
        "rotacao_rpm": "Rotação (rpm)",
        "temperatura_c": "Temperatura (°C)",
        "material": "Material",
    },
)
fig.show()

# Correlação para confirmar o que o gráfico mostra (vai de -1 a 1)
correlacao = df["rotacao_rpm"].corr(df["temperatura_c"])
print(f"Correlação entre rotação e temperatura: {correlacao:.3f}")

print("\nMédias por material:")
print(df.groupby("material")[["rotacao_rpm", "temperatura_c"]].mean().round(1))
