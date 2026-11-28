# Aula 02 - Condicionais - Exercício 05: Cálculo de abastecimento e descontos em combustíveis
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 27)

'''
Enunciado:
Um estabelecimento está vendendo combustíveis com descontos variados:
- Etanol (E): R$ 1,70/litro. Se litros >= 15, desconto de 4% por litro. Senão, 3% por litro.
- Diesel (D): R$ 2,00/litro. Se litros >= 15, desconto de 5% por litro. Senão, 3% por litro.
- Gasolina (G): R$ 4,50/litro. Se litros >= 20, desconto de 3% por litro. Senão, sem desconto.
Escreva um programa que leia a quantidade de litros vendidos e o tipo de combustível (E, D, G) e calcule o valor a ser pago pelo cliente.
'''

litros = float(input("Quantidade de litros: "))
tipo = input("Combustível (E - etanol, D - diesel, G - gasolina): ").strip().upper()

if litros < 0:
    print("A quantidade de litros não pode ser negativa.")
elif tipo != "E" and tipo != "D" and tipo != "G":
    print("Tipo de combustível inválido.")
else:
    if tipo == "E":
        preco = 1.70
        if litros >= 15:
            taxa = 0.04
        else:
            taxa = 0.03
    elif tipo == "D":
        preco = 2.00
        if litros >= 15:
            taxa = 0.05
        else:
            taxa = 0.03
    else:
        preco = 4.50
        if litros >= 20:
            taxa = 0.03
        else:
            taxa = 0

    desconto = preco * litros * taxa
    total = preco * litros - desconto
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Valor a pagar: R$ {total:.2f}")
