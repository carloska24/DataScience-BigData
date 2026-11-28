# Aula 02 - Estrutura de repetição - Exercício 03: Acumulador numérico e somatório de 10 valores
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 42)

'''
Enunciado:
3) solicitar 10 números e calcular a soma total.
'''

soma = 0
for i in range(1, 11):
    numero = float(input(f"Digite o {i}º número: "))
    soma += numero

print(f"Soma total: {soma:.2f}")
