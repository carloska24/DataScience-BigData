# Aula 02 - Condicionais - Exercício 14: Desconto comercial para compra expressiva ou cliente VIP (Operador OR)
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 34)

'''
Enunciado:
Solicite o valor de uma compra e informe se o cliente é VIP. O cliente receberá 10% de desconto quando a compra for superior a R$ 500 ou ele for VIP.
'''

valor = float(input("Valor da compra: "))
vip = input("O cliente é VIP? (S/N): ").strip().upper()

if valor < 0:
    print("O valor da compra não pode ser negativo.")
elif vip != "S" and vip != "N":
    print("Resposta inválida. Digite S ou N.")
else:
    if valor > 500 or vip == "S":
        desconto = valor * 0.10
    else:
        desconto = 0

    total = valor - desconto
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Valor a pagar: R$ {total:.2f}")
