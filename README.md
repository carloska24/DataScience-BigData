![Data Science e Big Data na Indústria](assets/banner.jpg)

# Estudos de Data Science & Big Data

Materiais, exemplos e exercícios de **Data Science e Big Data na Indústria** e **Python para Data Science**, organizados por disciplina e pela numeração dos PDFs. Aluno: **Carlos Alexandre Duarte Pereira**.

[Disciplinas e sequência de estudo](#comece-por-aqui) · [Projeto aplicado](#projeto-de-manutencao-industrial) · [Como executar](#como-executar) · [Guias de apoio](#guias-de-apoio)

## Comece por aqui

1. Escolha a disciplina na tabela abaixo.
2. Leia o PDF da aula e consulte os exemplos disponíveis na pasta correspondente.
3. Resolva os exercícios e compare com os notebooks ou scripts da mesma aula.
4. Use o [projeto de manutenção industrial](Projeto/README.md) para estudar a aplicação integrada dos conteúdos.

| Disciplina | Materiais disponíveis | Guia |
| --- | --- | --- |
| Data Science e Big Data na Indústria | PDFs das aulas 01 a 05; exemplos e exercícios das aulas 02, 03 e 05 | [Abrir disciplina](Data_Science_e_Big_Data_na_Industria/README.md) |
| Python para Data Science | Aula01: análise e gráficos; Aula02: condicionais e repetição; Aula03: estruturas de dados e funções (28 exemplos) | [Abrir disciplina](Materia%20Python%20para%20Data%20Science/README.md) |

Na disciplina de Python, estude na ordem **Aula01 → Aula02 → Aula03**. Para Data Science e Big Data na Indústria, acompanhe os **PDFs 01 a 05** e use as resoluções disponíveis nas aulas 02, 03 e 05.

## Estrutura do repositório

```text
DataScience-BigData/
├── Data_Science_e_Big_Data_na_Industria/
│   ├── PDFS AULAS/          # Aulas 01 a 05
│   ├── Aula02/              # Pandas e análise exploratória
│   ├── Aula03/              # Consumo energético
│   └── Aula05/              # Agrupamento com K-Means
├── Materia Python para Data Science/
│   ├── Aula01/              # Análise de dados e gráficos
│   ├── Aula02/              # Condicionais e repetição
│   └── Aula03/              # Estruturas de dados e funções
├── Projeto/                 # Manutenção industrial
├── doc/                     # Execução, organização e bases de dados
├── assets/                  # Imagens compartilhadas
└── requirements.txt         # Dependências gerais
```

A numeração reinicia em cada disciplina. A correspondência dos nomes antigos está no [histórico da organização](doc/ORGANIZACAO.md). Os exercícios da Aula02 de Python estão separados em **15 de condicionais** e **5 de repetição**, com a numeração do PDF em cada bloco.

<a id="projeto-de-manutencao-industrial"></a>
## Projeto de manutenção industrial

O estudo da **S&M Industry Tech** investiga condições associadas a falhas em cinco máquinas. A base original tem 5.050 registros. Após remover 50 duplicatas exatas, restam 5.000 registros, dos quais 903 têm falha (18,06%).

1. Explorar temperatura, vibração, pressão, corrente elétrica e horas de operação. Na preparação, verificar datas e valores ausentes e sinalizar medições extremas.
2. Classificar a ocorrência de falha no próprio registro. Comparar Árvore de Decisão, Random Forest e Regressão Logística com uma referência majoritária, usando divisão temporal de aproximadamente 60% para treino, 20% para validação e 20% para teste.
3. Identificar perfis operacionais com K-Means a partir das variáveis operacionais. Calcular a taxa de falhas de cada grupo após o agrupamento.
4. Reproduzir operações de leitura, filtragem e agregação com PySpark local e conferir os resultados com Pandas.

### Resultados

A **Random Forest** foi escolhida pelo maior F1 na validação. No teste final, com 1.000 registros, obteve **82,50% de acurácia, 58,44% de precisão, 23,94% de recall e F1 de 0,340**. Detectou 45 das 188 falhas e deixou 143 sem identificar, o que limita seu uso para apoiar decisões de manutenção. [Comparação na validação](Projeto/resultados/comparacao_validacao.csv) · [Métricas de teste](Projeto/resultados/metricas_teste.json)

O K-Means identificou três perfis. O grupo com maiores médias de horas de operação e vibração teve a maior proporção de registros com falha (31,95%). [Perfis dos grupos](Projeto/resultados/perfis_clusters.csv) · [Resultados exportados](Projeto/resultados/)

### Arquivos do projeto

| Para consultar | Arquivos |
| --- | --- |
| Enunciado e dados | [Enunciado original](Projeto/doc/Projeto%20P%C3%B3s%20Data%20Science%20e%20BigData.pdf) · [Base original](Projeto/data/dados_manutencao.csv) |
| Código, gráficos e análises | [Notebook principal](Projeto/Projeto_Manutencao_Industrial.ipynb) |
| Conclusões e recomendações | [Relatório em Markdown](Projeto/entregas/Etapa_6_Relatorio_Final.md) · [Relatório em notebook](Projeto/entregas/Etapa_6_Relatorio_Final.ipynb) |
| Apresentação | [Slides em PowerPoint](Projeto/entregas/Apresentacao_Manutencao_Industrial.pptx) · [Guia de estudo](Projeto/entregas/GUIA_ESTUDO.md) · [Roteiro](Projeto/entregas/Roteiro_Apresentacao.md) |

<a id="como-executar"></a>
## Como executar

Na raiz do repositório, prepare um ambiente para os notebooks:

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
```

No VS Code, abra o notebook e selecione esse ambiente como kernel. Consulte o [guia de execução](doc/COMO_EXECUTAR.md) para os diretórios de trabalho e entradas de dados.

| Material | Orientação |
| --- | --- |
| Data Science — Aula02 | Abra o notebook na pasta da aula e mantenha os CSVs em `dados/`. [Guia](Data_Science_e_Big_Data_na_Industria/Aula02/LEIA-ME_Aula02.md) |
| Data Science — Aula03 | Use a pasta da aula como diretório de trabalho; a entrega Colab contém a base incorporada. [Guia](Data_Science_e_Big_Data_na_Industria/Aula03/README.md) |
| Data Science — Aula05 | Dados incorporados aos notebooks. [Guia](Data_Science_e_Big_Data_na_Industria/Aula05/README.md) |
| Python — Aula01 | Três exercícios com gráficos, notebooks e scripts. [Guia](Materia%20Python%20para%20Data%20Science/Aula01/README.md) |
| Python — Aula02 | Os programas recebem dados pelo teclado; use ponto nos decimais. [Guia](Materia%20Python%20para%20Data%20Science/Aula02/README.md) |
| Projeto | Ambiente próprio com as dependências de `Projeto/requirements.txt`. [Guia](Projeto/README.md) |

Os scripts da Aula02 de Python usam somente a biblioteca padrão e podem ser executados sem instalar as dependências de análise de dados. Os notebooks precisam de um kernel Python com Jupyter.

Ambientes virtuais locais não são enviados ao GitHub. Se um ambiente estava dentro de uma pasta movida, recrie-o no novo caminho antes de utilizá-lo.

## Guias de apoio

- [Organização e correspondência entre nomes antigos e atuais](doc/ORGANIZACAO.md)
- [Bases de dados e resultados](doc/BASES_DE_DADOS.md)
- [Como executar](doc/COMO_EXECUTAR.md)

## Autoria

- **Aluno:** Carlos Alexandre Duarte Pereira ([carloska24](https://github.com/carloska24))
- **Professor:** Prof. Me. Daniel Vieira
