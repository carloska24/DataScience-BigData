# Aula 02 - Estrutura de repetição - Exercício 02: Tabuada interativa de 1 a 10 com laço for
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 42)

'''
Enunciado:
2) Solicitar um número e apresentar sua tabuada de 1 a 10 utilizando for.
'''

numero = int(input("Digite um número para a tabuada: "))

for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
