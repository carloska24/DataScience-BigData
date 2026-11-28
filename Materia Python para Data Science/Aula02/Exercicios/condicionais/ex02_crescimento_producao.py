# Aula 02 - Condicionais - Exercício 02: Percentual de crescimento da produção
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 26)

'''
Enunciado:
Escreva um programa que solicite o percentual de crescimento de produção de uma empresa e informe se houve um crescimento (porcentagem positiva) ou um decrescimento (porcentagem negativa).
'''

percentual = float(input("Digite o percentual de crescimento da produção: "))

if percentual > 0:
    print("Houve crescimento da produção.")
elif percentual < 0:
    print("Houve decrescimento da produção.")
else:
    print("Não houve alteração na produção.")
