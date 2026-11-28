# Aula 02 - Condicionais - Exercício 13: Controle de acesso e autenticação de usuários (Operador AND)
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 02 - Python para Data Science.pdf (página 34)

'''
Enunciado:
Solicite o nome de usuário e a senha. Permita o acesso apenas quando o usuário for 'admin' e a senha for '1234'.
'''

usuario = input("Nome de usuário: ")
senha = input("Senha: ")

if usuario == "admin" and senha == "1234":
    print("Acesso permitido.")
else:
    print("Acesso negado.")
