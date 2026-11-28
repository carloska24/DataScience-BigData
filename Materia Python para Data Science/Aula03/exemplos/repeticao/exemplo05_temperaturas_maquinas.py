# Aula03 - Temperaturas de uma quantidade de máquinas
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 7–8

quantidade = int(input("Quantas máquinas deseja analisar? "))
soma = 0
alertas = 0

for i in range(quantidade):
    temperatura = float(input(f"Temperatura da máquina {i + 1}: "))
    soma += temperatura
    if temperatura > 80:
        alertas += 1
        print("ALERTA: temperatura elevada!")
    else:
        print("Temperatura normal.")

if quantidade > 0:
    media = soma / quantidade
    print(f"Temperatura média: {media:.2f} °C")
    print(f"Quantidade de alertas: {alertas}")
else:
    print("Nenhuma máquina analisada.")
