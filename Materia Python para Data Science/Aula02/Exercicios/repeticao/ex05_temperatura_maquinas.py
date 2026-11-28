# Aula 02 - Estrutura de repetição - Exercício 05: Inspeção térmica de 10 máquinas: contagem em alerta e média
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 42)

'''
Enunciado:
5) solicitar a temperatura de 10 máquinas, contar quantas ultrapassaram 80 °C e calcular a temperatura média.
'''

soma = 0
acima80 = 0
for i in range(1, 11):
    temperatura = float(input(f"Temperatura da máquina {i} em °C: "))
    soma += temperatura
    if temperatura > 80:
        acima80 += 1

media = soma / 10
print("Máquinas acima de 80 °C:", acima80)
print(f"Temperatura média: {media:.2f} °C")
