# Aula 02 - Condicionais - Exercício 06: Variação de vendas imobiliárias e diretrizes de gestão
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 28)

'''
Enunciado:
Em uma empresa de venda de imóveis você precisa criar um código que analise os dados de vendas anuais para ajudar a diretoria na tomada de decisão. O código precisa coletar os dados de quantidade de venda durante os anos de 2022 e 2023 e fazer um cálculo de variação percentual:
- Acima de 20%: bonificação para o time de vendas.
- Entre 2% e 20%: pequena bonificação para time de vendas.
- Entre 2% e -10%: planejamento de políticas de incentivo às vendas.
- Abaixo de -10%: corte de gastos.
'''

vendas2022 = int(input("Quantidade de imóveis vendidos em 2022: "))
vendas2023 = int(input("Quantidade de imóveis vendidos em 2023: "))

if vendas2022 < 0 or vendas2023 < 0:
    print("As vendas não podem ser negativas.")
elif vendas2022 == 0:
    print("Não é possível calcular a variação percentual com vendas de 2022 iguais a zero.")
else:
    variacao = (vendas2023 - vendas2022) / vendas2022 * 100
    print(f"Variação: {variacao:.2f}%")
    if variacao > 20:
        print("Bonificação para o time de vendas.")
    # O PDF repete 2% em duas faixas; aqui 2% entra na pequena bonificação.
    elif variacao >= 2:
        print("Pequena bonificação para time de vendas.")
    elif variacao >= -10:
        print("Planejamento de políticas de incentivo às vendas.")
    else:
        print("Corte de gastos.")
