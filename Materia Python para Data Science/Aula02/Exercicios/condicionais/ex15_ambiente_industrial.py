# Aula 02 - Condicionais - Exercício 15: Monitoramento de temperatura e umidade crítica (Operador AND)
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 34)

'''
Enunciado:
Solicite a temperatura e a umidade de um ambiente industrial. Exiba um alerta quando a temperatura ultrapassar 35 °C e a umidade estiver abaixo de 30%.
'''

temperatura = float(input("Temperatura do ambiente em °C: "))
umidade = float(input("Umidade do ambiente em %: "))

if temperatura > 35 and umidade < 30:
    print("ALERTA: temperatura alta e umidade baixa!")
else:
    print("Sem alerta de temperatura alta junto com umidade baixa.")
