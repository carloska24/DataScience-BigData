# Aula 02 - Condicionais - Exercício 10: Avaliação de desempenho de vendas com validação de metas
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 32)

'''
Enunciado:
Uma empresa deseja analisar o desempenho mensal de seus vendedores. Desenvolva um programa que solicite o nome de um vendedor, sua meta mensal e o valor total vendido.
O programa deverá calcular o percentual de atingimento da meta e classificar o desempenho:
- Abaixo de 80%: Abaixo da meta
- 80% até menos de 100%: Próximo da meta
- 100% até menos de 120%: Meta atingida
- 120% ou mais: Meta superada
Valide se a meta é maior que zero e se as vendas não são negativas.
'''

nome = input("Nome do vendedor: ")
meta = float(input("Meta mensal: "))
vendas = float(input("Valor total vendido: "))

if meta <= 0:
    print("A meta deve ser maior que zero.")
elif vendas < 0:
    print("As vendas não podem ser negativas.")
else:
    percentual = vendas / meta * 100
    print("Vendedor:", nome)
    print(f"Percentual da meta: {percentual:.2f}%")
    if percentual < 80:
        print("Abaixo da meta")
    elif percentual < 100:
        print("Próximo da meta")
    elif percentual < 120:
        print("Meta atingida")
    else:
        print("Meta superada")
