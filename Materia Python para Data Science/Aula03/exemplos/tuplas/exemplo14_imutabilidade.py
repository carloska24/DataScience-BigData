# Aula03 - Imutabilidade da tupla
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 23

produto = (101, "Notebook", 3500.00)
try:
    produto[2] = 4000.00
except TypeError:
    print("TypeError: não é possível alterar um elemento da tupla.")

print("A tupla continua igual:", produto)
