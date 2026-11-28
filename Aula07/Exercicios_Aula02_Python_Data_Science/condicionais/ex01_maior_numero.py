45# Aula 07 - Condicionais - Exercício 01: Maior entre dois números
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 26)

'''
Enunciado:
Escreva um programa que peça à pessoa usuária para fornecer dois números e exibir o número maior.
'''

numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

if numero1 > numero2:
    print("Maior número:", numero1)
elif numero2 > numero1:
    print("Maior número:", numero2)
else:
    print("Os dois números são iguais:", numero1)
