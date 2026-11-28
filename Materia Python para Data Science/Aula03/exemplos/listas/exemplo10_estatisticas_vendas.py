# Aula03 - Estatísticas das vendas
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 18

vendas = [150, 280, 350, 120, 500]
total = sum(vendas)
quantidade = len(vendas)
media = total / quantidade
maior = max(vendas)
menor = min(vendas)

print(f"Total: R$ {total:.2f}")
print(f"Quantidade: {quantidade}")
print(f"Média: R$ {media:.2f}")
print(f"Maior venda: R$ {maior:.2f}")
print(f"Menor venda: R$ {menor:.2f}")
