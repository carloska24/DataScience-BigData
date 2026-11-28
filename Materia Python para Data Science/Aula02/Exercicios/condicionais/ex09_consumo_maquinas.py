# Aula 02 - Condicionais - Exercício 09: Consumo energético e classificação de máquinas industriais
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 31)

'''
Enunciado:
Uma empresa deseja identificar o nível de consumo energético de suas máquinas. Solicite o nome da máquina, sua potência em kW e a quantidade de horas de funcionamento.
Calcule o consumo: Consumo (kWh) = Potência (kW) × Horas.
Classifique o resultado conforme faixas didáticas:
- Menos de 100 kWh: Baixo consumo.
- De 100 até menos de 300 kWh: Consumo moderado.
- 300 kWh ou mais: Alto consumo.
'''

nome = input("Nome da máquina: ")
potencia = float(input("Potência em kW: "))
horas = float(input("Horas de funcionamento: "))

if potencia < 0 or horas < 0:
    print("A potência e as horas não podem ser negativas.")
else:
    consumo = potencia * horas
    print("Máquina:", nome)
    print(f"Consumo: {consumo:.2f} kWh")
    if consumo < 100:
        print("Baixo consumo")
    elif consumo < 300:
        print("Consumo moderado")
    else:
        print("Alto consumo")
