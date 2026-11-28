# Aula03 - Função que recebe uma lista de dicionários
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 52–53

def calcular_faturamento(vendas):
    total = 0
    for venda in vendas:
        total += venda["quantidade"] * venda["preco"]
    return total

vendas = [
    {"produto": "Sensor de temperatura", "quantidade": 10, "preco": 85.00},
    {"produto": "Sensor de vibração", "quantidade": 5, "preco": 250.00},
    {"produto": "CLP", "quantidade": 3, "preco": 1800.00},
    {"produto": "Motor elétrico", "quantidade": 4, "preco": 950.00},
    {"produto": "Inversor de frequência", "quantidade": 2, "preco": 1500.00}
]
resultado = calcular_faturamento(vendas)
print(f"Faturamento: R$ {resultado:.2f}")
