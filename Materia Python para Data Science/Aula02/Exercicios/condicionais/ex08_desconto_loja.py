# Aula 02 - Condicionais - Exercício 08: Descontos progressivos por faixa de valor de compra
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 30)

'''
Enunciado:
Uma loja oferece descontos de acordo com o valor total da compra. Solicite o nome do cliente e o valor da compra:
- Abaixo de R$ 100: 0%
- De R$ 100 até menos de R$ 500: 5%
- De R$ 500 até menos de R$ 1.000: 10%
- R$ 1.000 ou mais: 15%
'''

nome = input("Nome do cliente: ")
valor = float(input("Valor da compra: "))

if valor < 0:
    print("O valor da compra não pode ser negativo.")
else:
    if valor < 100:
        taxa = 0
    elif valor < 500:
        taxa = 0.05
    elif valor < 1000:
        taxa = 0.10
    else:
        taxa = 0.15

    desconto = valor * taxa
    total = valor - desconto
    print("Cliente:", nome)
    print(f"Desconto: {taxa * 100:.0f}% (R$ {desconto:.2f})")
    print(f"Valor a pagar: R$ {total:.2f}")
