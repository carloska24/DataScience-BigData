# Aula03 - Faturamento da lista de vendas
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 30–31

vendas = [
    {"produto": "Notebook", "quantidade": 2, "preco": 3500.00},
    {"produto": "Mouse", "quantidade": 10, "preco": 150.00},
    {"produto": "Monitor", "quantidade": 3, "preco": 1200.00}
]

faturamento = 0
for venda in vendas:
    total = venda["quantidade"] * venda["preco"]
    faturamento += total
    print(venda["produto"], total)

print(f"Faturamento: R$ {faturamento:.2f}")
