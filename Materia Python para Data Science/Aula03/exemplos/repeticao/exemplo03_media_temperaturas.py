# Aula03 - Média de cinco temperaturas
# Aluno: Carlos Alexandre Duarte Pereira
# Fonte: Aula 03 - Python para Data Science.pdf, páginas 5

soma = 0
for i in range(5):
    temperatura = float(input(f"Temperatura {i + 1}: "))
    soma += temperatura

media = soma / 5
print(f"Temperatura média: {media:.2f} °C")
