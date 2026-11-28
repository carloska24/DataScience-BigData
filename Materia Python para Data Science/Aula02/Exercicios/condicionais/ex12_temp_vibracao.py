# Aula 02 - Condicionais - Exercício 12: Alerta preditivo de temperatura ou vibração (Operador OR)
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 34)

'''
Enunciado:
Um sistema monitora a temperatura e a vibração de uma máquina industrial. Criar um programa para permitir que o usuário digite a temperatura e o sistema emita um alerta quando a temperatura ultrapassar 80 °C ou a vibração ultrapassar 15 mm/s.
'''

temperatura = float(input("Temperatura da máquina em °C: "))
vibracao = float(input("Vibração da máquina em mm/s: "))

if temperatura > 80 or vibracao > 15:
    print("ALERTA: temperatura ou vibração acima do limite!")
else:
    print("Temperatura e vibração dentro dos limites.")
