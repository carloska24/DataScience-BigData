# Plano do Projeto Final: Dashboard de Máquinas Industriais com K-Means

- **Alunos:** Carlos Alexandre Duarte Pereira e Renan Rodrigues Dos Santos
- **Disciplina:** Python para Data Science
- **Professor:** Me. Daniel Vieira
- **Material de referência:** [Slides da Aula 05](Aula%2005%20-%20Python%20para%20Data%20Science.pdf) · [Enunciado do projeto](Projeto%20Python%20para%20Data%20Science.pdf) · [Base de dados](maquinas_industriais_100.csv)

Este arquivo é o roteiro que vamos seguir para fazer o projeto. A ideia é ir marcando cada item conforme for ficando pronto. O README final do repositório de entrega é outro arquivo, com outro formato (ver a seção 9).

---

## 1. O que o projeto pede

A empresa fictícia **S&M Analytics** contratou a turma para fazer uma interface em **Streamlit** que mostre os dados de máquinas industriais e agrupe as máquinas com o **K-Means**. O objetivo é encontrar padrões de funcionamento, comparar máquinas defeituosas e não defeituosas e ajudar a equipe de manutenção a decidir onde agir.

Lista do que o enunciado exige, item por item:

| Seção do enunciado | O que precisa ter | Onde vai ficar no app |
| --- | --- | --- |
| 1. Requisitos funcionais | Carregar o CSV | Upload de arquivo, com a base padrão carregada se nenhum arquivo for enviado |
| | Visualizar os registros | Tabela com `st.dataframe` |
| | Mostrar indicadores | Linha de KPIs com `st.metric` |
| | Gráficos interativos com Plotly | Seção de gráficos |
| | Aplicar o K-Means | Seção de Machine Learning |
| | Escolher de 2 a 6 clusters | `st.slider` na barra lateral |
| | Ver e analisar os grupos | Gráficos e tabela por cluster |
| 2. KPIs | Total de máquinas, defeituosas, % de defeituosas, temperatura média, corrente média, vibração média | 6 cartões de métrica |
| 3. Gráficos | 6 gráficos (pizza, barras, barras agrupadas, 2 dispersões, barras agrupadas por cluster) | Ver seção 6.5 e 6.7 |
| 4. K-Means | Usar produção, vibração, corrente e temperatura; padronizar com `StandardScaler`; não usar `status` no treino; tabela com as médias por cluster | Seção 6.6 e 6.7 |
| 5. Análise | Responder 5 perguntas | README do repositório de entrega |
| 6. Tecnologias | Python, Pandas, Plotly, Streamlit, Scikit-learn, Git e GitHub | `requirements.txt` e repositório |
| 7. Entrega | Repositório no GitHub com código, base, `requirements.txt` e `README.md` com as respostas | Ver seção 10 |

**Prazo:** até o fim da aula.

### Critérios de avaliação

| Critério | Nota | Onde isso está neste plano |
| --- | :---: | --- |
| Interface Streamlit e carregamento do CSV | 1,5 | Seções 6.1, 6.2 e 6.3 |
| Manipulação dos dados e indicadores | 1,5 | Seção 6.4 (KPIs) |
| Gráficos de análise exploratória | 2,0 | Seção 6.5 (4 gráficos sem cluster) |
| Implementação do K-Means | 2,0 | Seção 6.6 |
| Visualização dos clusters | 1,0 | Seção 6.7 |
| Respostas às cinco perguntas | 1,5 | Seções 7 e 9 |
| Organização e entrega no GitHub | 0,5 | Seções 4 e 10 |
| **Total** | **10,0** | |

Os gráficos exploratórios e o K-Means valem 4 dos 10 pontos, então é onde vale caprichar mais. As respostas das perguntas valem 1,5, o mesmo que a interface inteira, então não dá para deixar para escrever correndo no fim.

---

## 2. Conhecendo a base de dados

Arquivo: `maquinas_industriais_100.csv` (100 linhas, 7 colunas, sem valores nulos e sem linhas duplicadas).

| Coluna | Tipo | Descrição |
| --- | --- | --- |
| `maquina` | texto | Identificação da máquina (M01 até M100) |
| `turno` | texto | Manhã, Tarde ou Noite |
| `producao_unidades` | inteiro | Unidades produzidas |
| `vibracao_mm_s` | decimal | Vibração em mm/s |
| `corrente_a` | decimal | Corrente elétrica em ampères |
| `temperatura_c` | decimal | Temperatura em °C |
| `status` | texto | `Defeituosa` ou `Não defeituosa` |

O que já deu para ver numa primeira olhada:

- São **25 defeituosas** e **75 não defeituosas**.
- Por turno: Tarde tem 40 máquinas, Noite 32 e Manhã 28.
- Na média, as defeituosas produzem menos e têm vibração, corrente e temperatura mais altas que as outras. Isso vai ser confirmado (ou não) quando os clusters estiverem prontos.

Cuidados com a base:

- O CSV tem acentos (`Manhã`, `Não defeituosa`). O `pd.read_csv` já lê em UTF-8 por padrão, mas se aparecer caractere estranho é só passar `encoding="utf-8"`.
- A coluna `status` **não entra** no K-Means. Ela só é usada depois, para comparar com os grupos.

---

## 3. Preparando o ambiente

Seguindo o que foi mostrado nos slides, no terminal do VS Code:

```powershell
python -m venv .venv
```

```powershell
.venv\Scripts\Activate.ps1
```

```powershell
pip install streamlit pandas plotly scikit-learn
```

```powershell
pip freeze > requirements.txt
```

O `pip freeze` gera uma lista grande. Para o `requirements.txt` ficar limpo, a gente pode deixar só as quatro bibliotecas que usamos:

```text
streamlit
pandas
plotly
scikit-learn
```

Para rodar o app (aparece em `http://localhost:8501`):

```powershell
streamlit run app.py
```

Se o comando `streamlit` não for reconhecido, usar `python -m streamlit run app.py`, que também está nos slides.

---

## 4. Estrutura do repositório de entrega

O professor pede um repositório no GitHub. Vamos criar um repositório novo só para o projeto, com esta estrutura:

```text
dashboard-maquinas-kmeans/
├── app.py                        # código da aplicação Streamlit
├── maquinas_industriais_100.csv  # base de dados
├── requirements.txt              # bibliotecas usadas
└── README.md                     # descrição do projeto + respostas das 5 perguntas
```

O `.venv` não vai para o GitHub. Para isso, criar um `.gitignore` com:

```text
.venv/
__pycache__/
```

---

## 5. Ordem de trabalho

A ideia é fazer em partes pequenas e rodar o app a cada etapa, para não acumular erro.

- [ ] Criar a pasta, o `.venv` e instalar as bibliotecas
- [ ] Fazer o "Olá, mundo" do Streamlit para testar se está tudo funcionando
- [ ] Carregar o CSV e mostrar a tabela
- [ ] Montar os 6 KPIs
- [ ] Fazer os 4 gráficos que não dependem do K-Means
- [ ] Aplicar o K-Means com o slider de 2 a 6
- [ ] Fazer os 2 gráficos por cluster e a tabela de médias
- [ ] Rodar com K = 2, 3 e 4 e anotar o que mudou
- [ ] Escrever as respostas das 5 perguntas no README
- [ ] Gerar o `requirements.txt`, subir no GitHub e conferir o checklist final

---

## 6. Como vamos montar o `app.py`

O app vai ser um arquivo só, organizado em blocos na mesma ordem em que aparecem na tela. Os trechos abaixo são o esqueleto de cada parte. O código final vai sendo escrito e testado aos poucos.

### 6.1 Importações e configuração da página

```python
import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

st.set_page_config(page_title="S&M Analytics - Máquinas", layout="wide")

st.title("S&M Analytics")
st.header("Análise de Máquinas Industriais")
st.write("Dashboard para visualizar a base de máquinas e agrupar equipamentos com o K-Means.")
st.divider()
```

Aqui já usamos os comandos que vimos na aula: `st.title`, `st.header`, `st.write` e `st.divider`.

### 6.2 Carregar o CSV (requisito 1)

O enunciado fala em "carregar a base de dados no formato CSV". Vamos colocar um `st.file_uploader` para o usuário enviar o arquivo. Se ninguém enviar nada, o app usa a base que está na pasta, assim ele nunca abre vazio.

```python
@st.cache_data
def carregar_dados(arquivo):
    return pd.read_csv(arquivo)

arquivo = st.sidebar.file_uploader("Carregar base de dados (CSV)", type="csv")

if arquivo is not None:
    df = carregar_dados(arquivo)
else:
    df = carregar_dados("maquinas_industriais_100.csv")
```

O `@st.cache_data` evita ler o arquivo de novo toda vez que o usuário mexe em algum controle.

### 6.3 Visualizar os registros (requisito 1)

```python
st.subheader("Base de dados")
st.dataframe(df)
st.caption(f"{df.shape[0]} registros e {df.shape[1]} colunas")
```

### 6.4 KPIs (seção 2 do enunciado)

Seis cartões em duas linhas de três, usando `st.columns` e `st.metric`:

| KPI | Cálculo |
| --- | --- |
| Total de máquinas | `len(df)` |
| Máquinas defeituosas | `(df["status"] == "Defeituosa").sum()` |
| % de defeituosas | `defeituosas / total * 100` |
| Temperatura média | `df["temperatura_c"].mean()` |
| Corrente média | `df["corrente_a"].mean()` |
| Vibração média | `df["vibracao_mm_s"].mean()` |

```python
total = len(df)
defeituosas = (df["status"] == "Defeituosa").sum()
percentual = defeituosas / total * 100

col1, col2, col3 = st.columns(3)
col1.metric("Total de máquinas", total)
col2.metric("Máquinas defeituosas", defeituosas)
col3.metric("% defeituosas", f"{percentual:.1f}%")
# segunda linha com temperatura, corrente e vibração médias
```

Mostrar as médias com unidade (°C, A, mm/s) e duas casas decimais.

### 6.5 Gráficos sem cluster (seção 3 do enunciado)

| Gráfico | Tipo | Como fazer com Plotly |
| --- | --- | --- |
| Distribuição das máquinas por status | Pizza | `px.pie(df, names="status")` |
| Produção total por turno | Barras | `groupby("turno")["producao_unidades"].sum()` e depois `px.bar` |
| Quantidade de máquinas por turno e status | Barras agrupadas | `px.histogram(df, x="turno", color="status", barmode="group")` |
| Vibração x temperatura por status | Dispersão | `px.scatter(df, x="vibracao_mm_s", y="temperatura_c", color="status")` |

Ideias para deixar os gráficos mais fáceis de ler:

- Colocar título e nome dos eixos em português (parâmetros `title` e `labels`).
- Usar sempre a mesma cor para cada status nos gráficos (por exemplo vermelho para `Defeituosa` e verde ou azul para `Não defeituosa`), com `color_discrete_map`.
- Na dispersão, colocar `hover_data=["maquina", "turno"]` para aparecer qual máquina é cada ponto ao passar o mouse.
- Exibir com `st.plotly_chart(fig)` e colocar dois gráficos lado a lado com `st.columns(2)`.

### 6.6 K-Means (seção 4 do enunciado)

Passo a passo:

1. **Slider na barra lateral** para escolher o número de clusters, de 2 a 6:
   ```python
   k = st.sidebar.slider("Número de clusters (K)", min_value=2, max_value=6, value=3)
   ```
2. **Separar só as quatro variáveis pedidas** (sem `status`, sem `turno`, sem `maquina`):
   ```python
   variaveis = ["producao_unidades", "vibracao_mm_s", "corrente_a", "temperatura_c"]
   X = df[variaveis]
   ```
3. **Padronizar com `StandardScaler`.** As variáveis estão em escalas bem diferentes (produção na casa das centenas e vibração entre 0 e 7). Sem padronizar, a produção dominaria o cálculo de distância do K-Means.
   ```python
   X_padronizado = StandardScaler().fit_transform(X)
   ```
4. **Treinar o modelo e guardar o cluster de cada máquina:**
   ```python
   modelo = KMeans(n_clusters=k, random_state=42, n_init=10)
   df["cluster"] = modelo.fit_predict(X_padronizado)
   df["cluster"] = df["cluster"].astype(str)
   ```

Por que esses detalhes:

- `random_state=42` deixa o resultado igual toda vez que rodar. Sem isso, os grupos podem mudar a cada execução e as respostas do README deixam de bater com o que aparece na tela.
- Converter o cluster para texto faz o Plotly usar cores separadas para cada grupo, em vez de uma escala contínua.
- O `status` só volta a ser usado **depois** do treino, para ver como os defeitos se distribuem nos grupos.

### 6.7 Análise dos clusters (seções 3 e 4 do enunciado)

Os dois gráficos que faltam e a tabela pedida:

| Item | Como fazer |
| --- | --- |
| Vibração x temperatura por cluster (dispersão) | `px.scatter(df, x="vibracao_mm_s", y="temperatura_c", color="cluster")` |
| Defeituosas e não defeituosas por cluster (barras agrupadas) | `px.histogram(df, x="cluster", color="status", barmode="group")` |
| Características médias de cada cluster (tabela) | `df.groupby("cluster")[variaveis].mean().round(2)` |

Colocar a dispersão por status e a dispersão por cluster uma do lado da outra ajuda a comparar se os grupos batem com o status real.

Na tabela de médias, vale acrescentar duas colunas que ajudam a responder as perguntas:

- quantidade de máquinas em cada cluster;
- percentual de defeituosas em cada cluster.

Observação: o K-Means foi treinado com as quatro variáveis, mas a dispersão mostra só duas (vibração e temperatura). Por isso alguns pontos podem parecer "misturados" no gráfico. Isso é normal e vale comentar no README.

---

## 7. Como vamos responder as 5 perguntas

As respostas têm que sair do que aparece no dashboard, com números. Então primeiro rodamos o app, olhamos e anotamos, e só depois escrevemos.

| Pergunta | O que olhar no dashboard |
| --- | --- |
| 1. Qual cluster tem mais máquinas defeituosas? | Gráfico de barras por cluster e a coluna de % de defeituosas na tabela |
| 2. Quais características predominam nesse grupo? | Tabela de médias: comparar produção, vibração, corrente e temperatura desse cluster com os outros e com a média geral dos KPIs |
| 3. Existem máquinas não defeituosas parecidas com as defeituosas? | Ver se no cluster "problemático" aparecem máquinas `Não defeituosa`. Usar o hover da dispersão para anotar quais são (ex.: M0X, M0Y) |
| 4. Mudar o K melhora a interpretação? | Rodar com K = 2, 3 e 4, tirar print de cada um e preencher a tabela abaixo |
| 5. Como isso ajuda na manutenção preditiva? | Juntar o que foi visto: quais sinais indicam risco e o que a equipe de manutenção poderia fazer com eles |

Tabela de apoio para a pergunta 4 (preencher depois de rodar):

| K | Tamanho de cada cluster | Cluster com mais defeituosas (% de defeituosas) | Os grupos fazem sentido? |
| --- | --- | --- | --- |
| 2 | | | |
| 3 | | | |
| 4 | | | |

Atenção: **o número do cluster muda quando o K muda.** O "cluster 0" com K = 3 não é o mesmo grupo que o "cluster 0" com K = 4. Nas respostas, descrever o grupo pelas características (por exemplo "o grupo de vibração e temperatura altas") e não só pelo número.

Para a pergunta 3, lembrar que uma máquina não defeituosa no mesmo grupo das defeituosas pode ser uma máquina que **ainda** não deu problema. Esse é justamente o ponto da manutenção preditiva da pergunta 5.

---

## 8. Como vamos usar a IA

O professor sabe que usamos IA, então a regra que vamos seguir é usar como apoio, não para fazer tudo:

- **Pode:** tirar dúvida de sintaxe (Streamlit, Plotly, scikit-learn), entender mensagem de erro e revisar o texto do README.
- **Não vamos:** pedir o projeto inteiro pronto nem colar respostas sem ter olhado o dashboard.
- **As respostas das 5 perguntas** são escritas por nós, com base nos números que aparecerem na tela.
- **Cada parte do código** a gente tem que conseguir explicar. Se o professor perguntar o que faz o `StandardScaler` ou por que o `status` ficou fora do treino, precisamos saber responder.

---

## 9. Modelo do README de entrega

O README do repositório (o que o professor vai ler) vai seguir esta estrutura:

```markdown
# Dashboard de Máquinas Industriais com K-Means

Alunos: ...
Disciplina: Python para Data Science
Professor: Me. Daniel Vieira

## Descrição do projeto
O que é o projeto, para quem foi feito (S&M Analytics) e o que o dashboard mostra.

## Base de dados
Colunas, quantidade de registros e o que significa cada variável.

## Tecnologias utilizadas
Python, Pandas, Plotly, Streamlit, Scikit-learn, Git e GitHub.

## Como executar
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py

## Funcionalidades
KPIs, gráficos e K-Means com escolha de 2 a 6 clusters.

## Análise e interpretação dos resultados
### 1. Qual cluster apresenta a maior concentração de máquinas defeituosas?
### 2. Quais características operacionais são predominantes nesse grupo?
### 3. Existem máquinas não defeituosas com comportamento semelhante ao das defeituosas?
### 4. Alterar o número de clusters melhora a interpretação dos dados? (K = 2, 3 e 4)
### 5. Como os agrupamentos podem auxiliar numa estratégia de manutenção preditiva?
```

Se der tempo, colocar uns prints do dashboard no README. Não é obrigatório, mas ajuda quem for corrigir.

---

## 10. Checklist final antes de entregar

**Aplicação**
- [ ] O app abre com `streamlit run app.py` sem erro
- [ ] Dá para carregar um CSV e a tabela aparece
- [ ] Os 6 KPIs aparecem com os valores certos
- [ ] Os 6 gráficos estão feitos com Plotly e são do tipo pedido (pizza, barras, barras agrupadas, dispersão)
- [ ] O slider vai de 2 a 6 e muda os clusters
- [ ] O K-Means usa só as 4 variáveis, padronizadas com `StandardScaler`
- [ ] O `status` não entra no treino
- [ ] A tabela de médias por cluster aparece

**Repositório no GitHub**
- [ ] `app.py`
- [ ] `maquinas_industriais_100.csv`
- [ ] `requirements.txt`
- [ ] `README.md` com a descrição do projeto e as 5 respostas
- [ ] `.venv` fora do repositório
- [ ] Link do repositório enviado ao professor

**Conferência**
- [ ] Os números citados no README são os mesmos que o app mostra (mesmo `random_state`)
- [ ] Cada critério da tabela de avaliação (seção 1) foi atendido
