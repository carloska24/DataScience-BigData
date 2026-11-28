# Aula03 - Lista de tuplas de produtos
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 24

vendas = [
    ("Notebook", 3500),
    ("Mouse", 150),
    ("Monitor", 1200),
    ("Teclado", 250)
]
for produto, valor in vendas:
    print(f"{produto}: R$ {valor:.2f}")
