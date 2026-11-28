# Como executar os materiais

## Preparar o ambiente

Na raiz DataScience-BigData, usando Python 3:

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
```

Abra o repositório no VS Code com as extensões Python e Jupyter. Selecione `.venv/Scripts/python.exe` como kernel e execute as células em ordem. Para usar JupyterLab no navegador:

```powershell
.venv/Scripts/python.exe -m pip install jupyterlab
.venv/Scripts/python.exe -m jupyter lab
```

## Escolher o diretório de trabalho

| Material | Pasta relativa à raiz | Dados |
| --- | --- | --- |
| Data Science — Aula02 | `Data_Science_e_Big_Data_na_Industria/Aula02/` | Mantenha os CSVs em dados/ |
| Data Science — Aula03 | `Data_Science_e_Big_Data_na_Industria/Aula03/` | CSV ao lado do notebook completo; entrega Colab com base incorporada |
| Data Science — Aula05 | `Data_Science_e_Big_Data_na_Industria/Aula05/` | Dados incorporados |
| Python — Aula01 | `Materia Python para Data Science/Aula01/` | Dados incorporados; notebooks em notebooks/ e scripts nas pastas Aula01-Ex1 a Aula01-Ex3 |
| Python — Aula02 | `Materia Python para Data Science/Aula02/` | Entradas pelo teclado; não utiliza CSV |
| Projeto | `Projeto/` | Ambiente e instruções em [Projeto/README.md](../Projeto/README.md) |

Quando um notebook usa caminhos relativos, abra a pasta da aula no editor ou configure o diretório de trabalho para essa pasta. No Colab, siga as orientações de envio dos dados no guia da aula.

## Executar um exercício de Python no terminal

A partir da raiz do repositório:

```powershell
python "Materia Python para Data Science/Aula02/Exercicios/condicionais/ex01_maior_numero.py"
python "Materia Python para Data Science/Aula02/Exercicios/repeticao/ex01_while_1_a_100.py"
```

Os scripts da Aula02 usam somente Python básico. Informe números com ponto decimal, por exemplo 12.5. Para executar os notebooks, é necessário um kernel Jupyter.

A Aula01 utiliza pandas e matplotlib, conforme seu requirements.txt. Os scripts exibem gráficos; feche a janela para continuar quando necessário.

## Após mover pastas

Ambientes virtuais podem conter caminhos absolutos. Recrie o ambiente no novo local e selecione o kernel novamente. Nenhum ambiente virtual é enviado ao GitHub.

[Voltar ao índice](../README.md) · [Organização](ORGANIZACAO.md)
