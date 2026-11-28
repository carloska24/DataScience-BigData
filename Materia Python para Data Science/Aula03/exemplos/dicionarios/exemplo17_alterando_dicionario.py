# Aula03 - Alterando e adicionando informações
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 27

produto = {
    "codigo": 101,
    "nome": "Notebook",
    "preco": 3500.00,
    "estoque": 15
}

produto["preco"] = 3800.00
produto["categoria"] = "Informática"
print(produto)
