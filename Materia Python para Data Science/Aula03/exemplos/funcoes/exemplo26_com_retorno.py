# Aula03 - Função com retorno
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 44, 49–50

def calcular_venda(quantidade, preco):
    total = quantidade * preco
    return total

resultado = calcular_venda(5, 150)
print(f"Total: R$ {resultado:.2f}")
