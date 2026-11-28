# Aula03 - Repetir até acertar a senha
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 6

while True:
    senha = input("Digite a senha: ")
    if senha == "1234":
        print("Acesso permitido!")
        break
    print("Senha incorreta!")
