# Aula04 — Python para Data Science

- **Aluno:** Carlos Alexandre Duarte Pereira
- **Professor:** Me. Daniel Vieira

[PDF da aula](Aula%2004%20-%20Python%20para%20Data%20Science.pptx.pdf)

## Conteúdo da aula

1. Formatos de arquivo em Data Science: JSON, CSV, Parquet e HDF5.
2. Gráficos interativos com Plotly Express: barras, pizza, rosca, linhas, área, histograma, boxplot e dispersão.
3. Introdução ao Streamlit.

Os exemplos dos slides usam as bases `vendas_industriais_500.csv` e `vendas_industriais_500.json`. Os exercícios usam a base `usinagem.csv`.

## Exercícios

A base `usinagem.csv` tem 100 lotes produzidos em três máquinas CNC, com as colunas `id_lote`, `data`, `maquina`, `turno`, `material`, `rotacao_rpm`, `temperatura_c`, `tempo_ciclo_min`, `pecas_produzidas` e `pecas_defeituosas`.

| Nº | Exercício | Script |
| :---: | --- | --- |
| 1 | Importação e exploração dos dados | [exercicio01_exploracao.py](exercicios/exercicio01_exploracao.py) |
| 2 | Indicadores de produção | [exercicio02_indicadores.py](exercicios/exercicio02_indicadores.py) |
| 3 | Produtividade por máquina | [exercicio03_produtividade_maquina.py](exercicios/exercicio03_produtividade_maquina.py) |
| 4 | Análise da produção por turno | [exercicio04_producao_turno.py](exercicios/exercicio04_producao_turno.py) |
| 5 | Análise dos parâmetros de usinagem | [exercicio05_parametros_usinagem.py](exercicios/exercicio05_parametros_usinagem.py) |

## Como executar

Na pasta `Aula04`, crie e ative o ambiente virtual e instale as bibliotecas:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Depois execute um exercício de cada vez:

```powershell
python exercicios/exercicio03_produtividade_maquina.py
```

Os exercícios 3, 4 e 5 abrem o gráfico no navegador com `fig.show()`. Os resultados também aparecem no terminal.

## Resultados

### Exercício 1 — Importação e exploração dos dados

- A base tem **100 linhas e 10 colunas**.
- **Tipos de dados:**
  - inteiros: `id_lote`, `rotacao_rpm`, `pecas_produzidas` e `pecas_defeituosas`;
  - decimais: `temperatura_c` e `tempo_ciclo_min`;
  - texto: `data`, `maquina`, `turno` e `material`.
- **Valores nulos:** não há nenhum.
- O `describe()` mostra que a rotação vai de 800 a 3500 rpm, a temperatura de 35,4 a 84,4 °C e as peças produzidas por lote de 40 a 171.

### Exercício 2 — Indicadores de produção

| Indicador | Valor |
| --- | ---: |
| Temperatura média de operação | 61,69 °C |
| Velocidade média de rotação | 2192 rpm |
| Tempo médio de ciclo | 5,39 min |
| Temperatura máxima registrada | 84,40 °C |
| Total de peças produzidas | 7832 |
| Total de peças defeituosas | 363 |
| Total de peças aprovadas | 7469 |
| Percentual geral de peças defeituosas | 4,63% |

Taxa de defeitos por máquina:

| Máquina | Produzidas | Defeituosas | Taxa de defeitos |
| --- | ---: | ---: | ---: |
| CNC-01 | 2346 | 114 | 4,86% |
| CNC-02 | 3233 | 124 | 3,84% |
| CNC-03 | 2253 | 125 | 5,55% |

### Exercício 3 — Produtividade por máquina

**Qual máquina apresentou a maior produção total?**
A **CNC-02**, com 3233 peças. Ela também teve a menor taxa de defeitos (3,84%). A CNC-03 foi a que menos produziu (2253 peças) e a que teve a maior taxa de defeitos (5,55%).

### Exercício 4 — Análise da produção por turno

| Turno | Produzidas | Defeituosas | % defeituosas |
| --- | ---: | ---: | ---: |
| Manhã | 2421 | 113 | 4,67% |
| Tarde | 3563 | 156 | 4,38% |
| Noite | 1848 | 94 | 5,09% |

**Qual turno apresentou a menor taxa de defeitos?**
A **Tarde**, com 4,38%. Ela também é o turno que mais produz (45,5% da produção total). A Noite teve a maior taxa, 5,09%.

### Exercício 5 — Análise dos parâmetros de usinagem

**Existe uma relação aparente entre o aumento da velocidade de rotação e a temperatura de operação?**
Não. No gráfico de dispersão os pontos ficam espalhados, sem formar uma subida ou uma descida, e a correlação entre as duas variáveis é **-0,046**, praticamente zero.

Ao colorir os pontos por material, dá para ver que o material pesa mais que a rotação. O aço é usinado com rotação bem menor (média de 1380 rpm) e mesmo assim tem a temperatura média mais alta (64,3 °C). O alumínio e o latão trabalham por volta de 2600 rpm, com temperatura média parecida ou menor.

[Voltar à disciplina](../README.md)
