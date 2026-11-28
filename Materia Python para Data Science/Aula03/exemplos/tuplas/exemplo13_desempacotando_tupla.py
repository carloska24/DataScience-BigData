# Aula03 - Desempacotando uma tupla
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 22

produto = (101, "Notebook", 3500.00)
codigo, nome, preco = produto
print(f"Código: {codigo}")
print(f"Produto: {nome}")
print(f"Preço: R$ {preco:.2f}")
