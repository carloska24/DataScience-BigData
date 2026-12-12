# Exercício 1 - Importação e exploração dos dados
from pathlib import Path

import pandas as pd

# O CSV fica na pasta Aula04, uma pasta acima deste script
CAMINHO = Path(__file__).resolve().parent.parent / "usinagem.csv"

df = pd.read_csv(CAMINHO)

# Mostrar todas as colunas no terminal, sem cortar com "..."
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

print("=== Dez primeiros registros ===")
print(df.head(10))

print("\n=== Quantidade de linhas e colunas ===")
linhas, colunas = df.shape
print(f"Linhas: {linhas}")
print(f"Colunas: {colunas}")

print("\n=== Tipos de dados ===")
df.info()

print("\n=== Valores nulos por coluna ===")
print(df.isnull().sum())
print(f"Total de valores nulos: {df.isnull().sum().sum()}")

print("\n=== Resumo estatístico ===")
print(df.describe().round(2))
