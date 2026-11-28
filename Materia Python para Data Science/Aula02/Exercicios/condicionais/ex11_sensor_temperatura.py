# Aula 02 - Condicionais - Exercício 11: Monitoramento térmico de máquinas e alerta crítico
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 33)

'''
Enunciado:
Uma indústria utiliza sensores para monitorar a temperatura de suas máquinas. Desenvolva um programa que solicite o nome da máquina e sua temperatura atual em graus Celsius. Utilize estruturas condicionais para determinar o estado operacional:
- Abaixo de 40 °C: Operação normal
- De 40 °C até menos de 60 °C: Atenção
- De 60 °C até 80 °C: Alerta de aquecimento
- Acima de 80 °C: Temperatura crítica
Caso a temperatura seja crítica, apresente a mensagem: 'ALERTA: verificar imediatamente a máquina!'
'''

nome = input("Nome da máquina: ")
temperatura = float(input("Temperatura atual em °C: "))

print("Máquina:", nome)
if temperatura < 40:
    print("Operação normal")
elif temperatura < 60:
    print("Atenção")
elif temperatura <= 80:
    print("Alerta de aquecimento")
else:
    print("Temperatura crítica")
    print("ALERTA: verificar imediatamente a máquina!")
