# Aula03 - Funções que recebem uma lista
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 51

def calcular_total(vendas):
    return sum(vendas)

def calcular_media(vendas):
    return sum(vendas) / len(vendas)

vendas = [150, 280, 350, 120, 500]
print(calcular_total(vendas))
print(calcular_media(vendas))
