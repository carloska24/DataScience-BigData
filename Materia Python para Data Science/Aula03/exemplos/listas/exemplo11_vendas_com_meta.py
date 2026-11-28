# Aula03 - Cadastro de vendas e comparação com a meta
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 19

vendas = []
for i in range(5):
    valor = float(input("Digite o valor da venda: "))
    vendas.append(valor)

print("Vendas cadastradas:", vendas)
for valor in vendas:
    if valor >= 300:
        print(f"Venda que atingiu a meta: R$ {valor:.2f}")
    else:
        print(f"Venda abaixo da meta: R$ {valor:.2f}")
