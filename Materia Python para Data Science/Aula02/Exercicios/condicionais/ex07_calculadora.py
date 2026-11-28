# Aula 02 - Condicionais - Exercício 07: Calculadora aritmética com tratamento de divisão por zero
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 29)

'''
Enunciado:
Desenvolva um programa que solicite dois números e uma operação matemática (+, -, * ou /). Utilize estruturas condicionais para identificar a operação e apresentar o resultado. Caso o usuário escolha uma divisão por zero, exiba uma mensagem de erro.
'''

numero1 = float(input("Primeiro número: "))
numero2 = float(input("Segundo número: "))
operacao = input("Operação (+, -, * ou /): ").strip()

if operacao == "+":
    print("Resultado:", numero1 + numero2)
elif operacao == "-":
    print("Resultado:", numero1 - numero2)
elif operacao == "*":
    print("Resultado:", numero1 * numero2)
elif operacao == "/":
    if numero2 == 0:
        print("Erro: divisão por zero.")
    else:
        print("Resultado:", numero1 / numero2)
else:
    print("Operação inválida.")
