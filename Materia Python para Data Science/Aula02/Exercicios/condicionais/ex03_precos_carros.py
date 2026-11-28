# Aula 02 - Condicionais - Exercício 03: Preços médios de modelo automotivo por 3 anos
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 26)

'''
Enunciado:
Escreva um programa que leia valores médios de preços de um modelo de carro por 3 anos consecutivos e exiba o valor mais alto e mais baixo entre esses três anos.
'''

preco1 = float(input("Preço médio do carro no primeiro ano: "))
preco2 = float(input("Preço médio do carro no segundo ano: "))
preco3 = float(input("Preço médio do carro no terceiro ano: "))

maior = preco1
menor = preco1
if preco2 > maior:
    maior = preco2
if preco3 > maior:
    maior = preco3
if preco2 < menor:
    menor = preco2
if preco3 < menor:
    menor = preco3

print(f"Maior preço: R$ {maior:.2f}")
print(f"Menor preço: R$ {menor:.2f}")
