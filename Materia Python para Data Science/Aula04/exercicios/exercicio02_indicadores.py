# Exercício 2 - Indicadores de produção da base de dados usinagem
from pathlib import Path

import pandas as pd

CAMINHO = Path(__file__).resolve().parent.parent / "usinagem.csv"

df = pd.read_csv(CAMINHO)

# Mostrar todas as colunas no terminal, sem cortar com "..."
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

temperatura_media = df["temperatura_c"].mean()
rotacao_media = df["rotacao_rpm"].mean()
tempo_ciclo_medio = df["tempo_ciclo_min"].mean()
temperatura_maxima = df["temperatura_c"].max()
total_produzidas = df["pecas_produzidas"].sum()
total_defeituosas = df["pecas_defeituosas"].sum()
total_aprovadas = total_produzidas - total_defeituosas
percentual_defeituosas = total_defeituosas / total_produzidas * 100

print("=== Indicadores de produção ===")
print(f"Temperatura média de operação: {temperatura_media:.2f} °C")
print(f"Velocidade média de rotação: {rotacao_media:.2f} rpm")
print(f"Tempo médio de ciclo: {tempo_ciclo_medio:.2f} min")
print(f"Temperatura máxima registrada: {temperatura_maxima:.2f} °C")
print(f"Total de peças produzidas: {total_produzidas}")
print(f"Total de peças defeituosas: {total_defeituosas}")
print(f"Total de peças aprovadas: {total_aprovadas}")
print(f"Percentual geral de peças defeituosas: {percentual_defeituosas:.2f}%")

# Taxa de defeitos por máquina
por_maquina = df.groupby("maquina")[["pecas_produzidas", "pecas_defeituosas"]].sum()
por_maquina["taxa_defeitos_%"] = (
    por_maquina["pecas_defeituosas"] / por_maquina["pecas_produzidas"] * 100
).round(2)

print("\n=== Taxa de defeitos por máquina ===")
print(por_maquina)
