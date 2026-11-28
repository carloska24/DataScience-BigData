# Aula 02 - Estrutura de repetição - Exercício 04: Cálculo da média da turma com repetição e notas de alunos
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 42)

'''
Enunciado:
4) solicitar as notas de 5 alunos e calcular a média da turma.
'''

soma = 0
for i in range(1, 6):
    nota = float(input(f"Digite a nota do aluno {i}: "))
    soma += nota

media = soma / 5
print(f"Média da turma: {media:.2f}")
