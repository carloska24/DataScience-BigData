# Projeto Final - Python para Data Science
# Dashboard de máquinas industriais com K-Means (S&M Analytics)

import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

st.set_page_config(page_title="S&M Analytics - Máquinas", layout="wide")

# Cores fixas para o status aparecer igual em todos os gráficos
CORES_STATUS = {"Defeituosa": "#d62728", "Não defeituosa": "#2ca02c"}

# Variáveis usadas no K-Means (o status fica de fora)
# Ordem dos turnos ao longo do dia
ORDEM_TURNOS = {"turno": ["Manhã", "Tarde", "Noite"]}

VARIAVEIS = ["producao_unidades", "vibracao_mm_s", "corrente_a", "temperatura_c"]

# Nomes em português para os eixos dos gráficos
NOMES = {
    "producao_unidades": "Produção (unidades)",
    "vibracao_mm_s": "Vibração (mm/s)",
    "corrente_a": "Corrente (A)",
    "temperatura_c": "Temperatura (°C)",
    "turno": "Turno",
    "status": "Status",
    "cluster": "Cluster",
    "maquina": "Máquina",
}


@st.cache_data
def carregar_dados(arquivo):
    return pd.read_csv(arquivo)


# ---------------------------------------------------------------
# Título
# ---------------------------------------------------------------
st.title("S&M Analytics")
st.header("Análise de Máquinas Industriais")
st.write(
    "Dashboard para visualizar a base de máquinas industriais e agrupar "
    "os equipamentos com características parecidas usando o K-Means."
)
st.divider()

# ---------------------------------------------------------------
# Barra lateral: carregar o CSV e escolher o número de clusters
# ---------------------------------------------------------------
st.sidebar.header("Configurações")

arquivo = st.sidebar.file_uploader("Carregar base de dados (CSV)", type="csv")

if arquivo is not None:
    df = carregar_dados(arquivo)
    st.sidebar.success("Base carregada do arquivo enviado.")
else:
    df = carregar_dados("maquinas_industriais_100.csv")
    st.sidebar.info("Usando a base padrão: maquinas_industriais_100.csv")

k = st.sidebar.slider("Número de clusters (K)", min_value=2, max_value=6, value=3)

# ---------------------------------------------------------------
# Base de dados
# ---------------------------------------------------------------
st.subheader("Base de dados")
st.dataframe(df)
st.caption(f"{df.shape[0]} registros e {df.shape[1]} colunas")

# ---------------------------------------------------------------
# Indicadores (KPIs)
# ---------------------------------------------------------------
st.subheader("Indicadores de desempenho")

total = len(df)
defeituosas = (df["status"] == "Defeituosa").sum()
percentual = defeituosas / total * 100

col1, col2, col3 = st.columns(3)
col1.metric("Total de máquinas", total)
col2.metric("Máquinas defeituosas", defeituosas)
col3.metric("% de máquinas defeituosas", f"{percentual:.1f}%")

col4, col5, col6 = st.columns(3)
col4.metric("Temperatura média", f"{df['temperatura_c'].mean():.2f} °C")
col5.metric("Corrente elétrica média", f"{df['corrente_a'].mean():.2f} A")
col6.metric("Vibração média", f"{df['vibracao_mm_s'].mean():.2f} mm/s")

st.divider()

# ---------------------------------------------------------------
# Análise exploratória
# ---------------------------------------------------------------
st.subheader("Análise exploratória")

col1, col2 = st.columns(2)

# Pizza: distribuição por status
fig_status = px.pie(
    df,
    names="status",
    color="status",
    color_discrete_map=CORES_STATUS,
    title="Distribuição das máquinas por status",
)
col1.plotly_chart(fig_status)

# Barras: produção total por turno
producao_turno = df.groupby("turno")["producao_unidades"].sum().reset_index()
fig_producao = px.bar(
    producao_turno,
    x="turno",
    y="producao_unidades",
    text="producao_unidades",
    category_orders=ORDEM_TURNOS,
    labels=NOMES,
    title="Produção total por turno",
)
col2.plotly_chart(fig_producao)

col1, col2 = st.columns(2)

# Barras agrupadas: quantidade de máquinas por turno e status
fig_turno_status = px.histogram(
    df,
    x="turno",
    color="status",
    barmode="group",
    color_discrete_map=CORES_STATUS,
    category_orders=ORDEM_TURNOS,
    labels=NOMES,
    title="Quantidade de máquinas por turno e status",
)
fig_turno_status.update_layout(yaxis_title="Quantidade de máquinas")
col1.plotly_chart(fig_turno_status)

# Dispersão: vibração x temperatura por status
fig_disp_status = px.scatter(
    df,
    x="vibracao_mm_s",
    y="temperatura_c",
    color="status",
    color_discrete_map=CORES_STATUS,
    hover_data=["maquina", "turno"],
    labels=NOMES,
    title="Vibração x Temperatura por status",
)
col2.plotly_chart(fig_disp_status)

st.divider()

# ---------------------------------------------------------------
# Machine Learning - K-Means
# ---------------------------------------------------------------
st.subheader(f"Agrupamento com K-Means (K = {k})")
st.write(
    "O modelo usa produção, vibração, corrente e temperatura, padronizadas com o "
    "StandardScaler. A coluna status não entra no treinamento; ela só é usada "
    "depois para analisar os grupos."
)

# Padronização: as variáveis têm escalas muito diferentes
X = df[VARIAVEIS]
X_padronizado = StandardScaler().fit_transform(X)

# random_state fixo para o resultado ser sempre o mesmo
modelo = KMeans(n_clusters=k, random_state=42, n_init=10)
df["cluster"] = modelo.fit_predict(X_padronizado)
df["cluster"] = df["cluster"].astype(str)

col1, col2 = st.columns(2)

# Dispersão: vibração x temperatura por cluster
fig_disp_cluster = px.scatter(
    df.sort_values("cluster"),
    x="vibracao_mm_s",
    y="temperatura_c",
    color="cluster",
    hover_data=["maquina", "status"],
    labels=NOMES,
    title="Vibração x Temperatura por cluster",
)
col1.plotly_chart(fig_disp_cluster)

# Barras agrupadas: defeituosas e não defeituosas por cluster
fig_cluster_status = px.histogram(
    df.sort_values("cluster"),
    x="cluster",
    color="status",
    barmode="group",
    color_discrete_map=CORES_STATUS,
    labels=NOMES,
    title="Máquinas defeituosas e não defeituosas por cluster",
)
fig_cluster_status.update_layout(yaxis_title="Quantidade de máquinas")
col2.plotly_chart(fig_cluster_status)

st.caption(
    "Obs.: o K-Means usou as quatro variáveis, mas a dispersão mostra só vibração "
    "e temperatura. Por isso alguns pontos de clusters diferentes podem aparecer próximos."
)

# Tabela com as características médias de cada cluster
st.subheader("Características médias de cada cluster")

resumo = df.groupby("cluster")[VARIAVEIS].mean().round(2)
resumo["qtd_maquinas"] = df.groupby("cluster").size()
resumo["perc_defeituosas"] = (
    df.groupby("cluster")["status"]
    .apply(lambda s: (s == "Defeituosa").mean() * 100)
    .round(1)
)
resumo = resumo.rename(
    columns={
        **NOMES,
        "qtd_maquinas": "Qtd. de máquinas",
        "perc_defeituosas": "% defeituosas",
    }
)
st.dataframe(resumo)
