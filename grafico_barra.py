"""GRÁFICO EM BARRAS COM PYTHON - MATPLOTLIB"""
import matplotlib.pyplot as plt
import numpy as np

num_categorias = int(input("Digite o número de categorias para o gráfico de barras: ")) # Solicita ao usuário o número de categorias

categorias = [] # Lista para armazenar os nomes das categorias
valores = [] # Lista para armazenar os valores das categorias
for i in range(num_categorias): # Loop para coletar nomes e valores das categorias
    categoria = input(f"Digite o nome da categoria {i+1}: ") # Solicita o nome da categoria
    valor = float(input(f"Digite o valor para a categoria {i+1}: ")) # Solicita o valor da categoria
    categorias.append(categoria) # Adiciona o nome à lista
    valores.append(valor) # Adiciona o valor à lista

plt.bar(categorias, valores, color='blue') # Cria o gráfico de barras
plt.title("Gráfico de Barras Personalizado") # Define o título do gráfico
plt.xlabel("Categorias") # Define o rótulo do eixo X
plt.ylabel("Valores") # Define o rótulo do eixo Y
plt.grid(axis='y') # Adiciona uma grade ao eixo Y
plt.show() # Exibe o gráfico