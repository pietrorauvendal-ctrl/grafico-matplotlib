
import matplotlib.pyplot as plt
meses = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho']
vendas = [1200, 300, 348, 305, 360, 400]
plt.plot(meses, vendas)
plt.title("Vendas no Prineiro Semestre")
plt.xlabel("Meses")
plt.ylabel("Vendas")
plt.savefig("grafico_linhas.png")