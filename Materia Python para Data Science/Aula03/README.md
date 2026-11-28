# Aula03 — Python para Data Science

- **Aluno:** Carlos Alexandre Duarte Pereira
- **Professor:** Me. Daniel Vieira

[PDF da aula](Aula%2003%20-%20Python%20para%20Data%20Science.pdf) · [Notebook com todos os exemplos](notebooks/Exemplos_Aula03.ipynb)

## Roteiro de estudo

1. Repetição: while, for, senha e monitoramento de temperaturas.
2. Listas: criação, índices, alterações, métodos e estatísticas.
3. Tuplas: acesso, desempacotamento e imutabilidade.
4. Dicionários: chaves, valores e registros de vendas.
5. Aplicações: dados dinâmicos e listas de tuplas.
6. Funções: parâmetros, retorno e processamento de listas.

Foram preparados os **28 exemplos de código** das páginas 3 a 53. A numeração abaixo organiza os arquivos e não substitui a numeração por tema do PDF. Os dez exercícios das páginas 54 a 64 são outra seção e não foram resolvidos nesta etapa.

## Exemplos por tema

| Nº | Tema | Exemplo | Página do PDF |
| :---: | :--- | :--- | :---: |
| 01 | Repetição | [Contador com while](exemplos/repeticao/exemplo01_while_contador.py) | 3 |
| 02 | Repetição | [Contador com for](exemplos/repeticao/exemplo02_for_contador.py) | 4 |
| 03 | Repetição | [Média de cinco temperaturas](exemplos/repeticao/exemplo03_media_temperaturas.py) | 5 |
| 04 | Repetição | [Repetir até acertar a senha](exemplos/repeticao/exemplo04_senha.py) | 6 |
| 05 | Repetição | [Temperaturas de uma quantidade de máquinas](exemplos/repeticao/exemplo05_temperaturas_maquinas.py) | 7–8 |
| 06 | Listas | [Criando uma lista](exemplos/listas/exemplo06_criando_lista.py) | 12 |
| 07 | Listas | [Acessando elementos da lista](exemplos/listas/exemplo07_acessando_lista.py) | 13–14 |
| 08 | Listas | [Modificando um elemento da lista](exemplos/listas/exemplo08_modificando_lista.py) | 15 |
| 09 | Listas | [Adicionando, removendo e ordenando](exemplos/listas/exemplo09_metodos_lista.py) | 16–17 |
| 10 | Listas | [Estatísticas das vendas](exemplos/listas/exemplo10_estatisticas_vendas.py) | 18 |
| 11 | Listas | [Cadastro de vendas e comparação com a meta](exemplos/listas/exemplo11_vendas_com_meta.py) | 19 |
| 12 | Tuplas | [Criando e acessando uma tupla](exemplos/tuplas/exemplo12_criando_tupla.py) | 21 |
| 13 | Tuplas | [Desempacotando uma tupla](exemplos/tuplas/exemplo13_desempacotando_tupla.py) | 22 |
| 14 | Tuplas | [Imutabilidade da tupla](exemplos/tuplas/exemplo14_imutabilidade.py) | 23 |
| 15 | Tuplas | [Lista de tuplas de produtos](exemplos/tuplas/exemplo15_lista_de_tuplas.py) | 24 |
| 16 | Dicionários | [Criando e acessando um dicionário](exemplos/dicionarios/exemplo16_criando_dicionario.py) | 26 |
| 17 | Dicionários | [Alterando e adicionando informações](exemplos/dicionarios/exemplo17_alterando_dicionario.py) | 27 |
| 18 | Dicionários | [Exibindo chaves e valores](exemplos/dicionarios/exemplo18_percorrendo_dicionario.py) | 28–29 |
| 19 | Dicionários | [Lista de dicionários de vendas](exemplos/dicionarios/exemplo19_lista_de_dicionarios.py) | 30 |
| 20 | Dicionários | [Faturamento da lista de vendas](exemplos/dicionarios/exemplo20_faturamento_vendas.py) | 30–31 |
| 21 | Aplicações de listas e tuplas | [Lista para dados que mudam](exemplos/aplicacoes/exemplo21_lista_dinamica.py) | 32–33 |
| 22 | Aplicações de listas e tuplas | [Tupla com os meses do ano](exemplos/aplicacoes/exemplo22_meses_do_ano.py) | 34–35 |
| 23 | Aplicações de listas e tuplas | [Usando listas e tuplas em conjunto](exemplos/aplicacoes/exemplo23_listas_e_tuplas.py) | 38–40 |
| 24 | Funções | [Função sem parâmetros](exemplos/funcoes/exemplo24_sem_parametros.py) | 47 |
| 25 | Funções | [Função com parâmetros](exemplos/funcoes/exemplo25_com_parametros.py) | 48 |
| 26 | Funções | [Função com retorno](exemplos/funcoes/exemplo26_com_retorno.py) | 44, 49–50 |
| 27 | Funções | [Funções que recebem uma lista](exemplos/funcoes/exemplo27_recebendo_lista.py) | 51 |
| 28 | Funções | [Função que recebe uma lista de dicionários](exemplos/funcoes/exemplo28_recebendo_dicionarios.py) | 52–53 |

## Como executar

No VS Code ou Jupyter, abra o notebook e selecione um kernel Python 3. Execute as células em ordem e responda às entradas solicitadas. Os exemplos não usam bibliotecas externas.

Para executar um script a partir da raiz do repositório:

```powershell
python "Materia Python para Data Science/Aula03/exemplos/repeticao/exemplo03_media_temperaturas.py"
```

Cada script é independente. Os dados fixos reproduzem os exemplos do PDF; os exemplos que pedem digitação usam input. No exemplo de tuplas, o erro de alteração é demonstrado com try/except para o notebook continuar.

## Conferência

Os exemplos foram conferidos visualmente com os slides e passaram em 70 verificações: 28 execuções individuais, 28 execuções em sequência e 14 casos adicionais. Os testes executaram o código com Python; não foi aberta uma sessão Jupyter.

Foram mantidos os valores dos slides e acrescentadas definições nos arquivos que dependiam de exemplos anteriores. Na página 19, a mensagem foi ajustada para indicar que um valor igual à meta também a atingiu.

## Material de apoio

[Guia prático de Git e VS Code](Guia%20Pra%CC%81tico_%20Git%20%2B%20VS%20Code.png)

[Voltar à disciplina](../README.md)
