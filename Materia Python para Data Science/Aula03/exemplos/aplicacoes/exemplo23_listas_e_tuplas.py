# Aula03 - Usando listas e tuplas em conjunto
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 38–40

vendas = [
    ("Notebook", 2, 3500.00),
    ("Mouse", 10, 150.00),
    ("Monitor", 3, 1200.00)
]
vendas.append(("Teclado", 5, 250.00))

for produto, quantidade, preco in vendas:
    total = quantidade * preco
    print(f"{produto}: R$ {total:.2f}")
