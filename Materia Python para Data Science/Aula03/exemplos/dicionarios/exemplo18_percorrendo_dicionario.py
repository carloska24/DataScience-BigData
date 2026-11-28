# Aula03 - Exibindo chaves e valores
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 28–29

produto = {
    "codigo": 101,
    "nome": "Notebook",
    "preco": 3500.00,
    "estoque": 15
}

produto["preco"] = 3800.00
produto["categoria"] = "Informática"
for chave, valor in produto.items():
    print(f"{chave}: {valor}")
