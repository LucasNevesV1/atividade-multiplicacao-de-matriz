import numpy as np

# Função para ler uma matriz de um arquivo .txt
def ler_matriz(arquivo):
    with open(arquivo, 'r') as f:
        matriz = [list(map(int, linha.split())) for linha in f.readlines()]
    return matriz

# Função para verificar se a matriz é quadrada
def verificar_matriz_quadrada(matriz):
    linhas = len(matriz)
    colunas = len(matriz[0])
    return linhas == colunas

# Funções matemáticas
def somar(a, b):
    return a + b

def multiplicar(a, b):
    return a * b

# Função para multiplicar duas matrizes
def multiplicar_matrizes(matriz1, matriz2):
    tamanho = len(matriz1)
    matriz_resultante = [[0] * tamanho for _ in range(tamanho)]
   
    for i in range(tamanho):
        for j in range(tamanho):
            soma = 0
            for k in range(tamanho):
                produto = multiplicar(matriz1[i][k], matriz2[k][j])
                soma = somar(soma, produto)
                print(f"Calculando elemento [{i}][{j}]: {matriz1[i][k]} * {matriz2[k][j]} = {produto}, soma parcial = {soma}")
            matriz_resultante[i][j] = soma
    return matriz_resultante

# Função para exibir uma matriz
def exibir_matriz(matriz, nome):
    print(f"\n{nome}:")
    for linha in matriz:
        print(" ".join(map(str, linha)))

# Programa principal
def main():
    # Arquivos contendo as matrizes
    arquivo1 = 'matriz1.txt'
    arquivo2 = 'matriz2.txt'
   
    # Leitura das matrizes
    matriz1 = ler_matriz(arquivo1)
    matriz2 = ler_matriz(arquivo2)
   
    # Verificação de matrizes quadradas
    if not verificar_matriz_quadrada(matriz1) or not verificar_matriz_quadrada(matriz2):
        print("Erro: As matrizes não são quadradas!")
        return
   
    # Exibição das matrizes originais
    exibir_matriz(matriz1, "Matriz 1")
    exibir_matriz(matriz2, "Matriz 2")
   
    # Multiplicação das matrizes
    matriz_resultante = multiplicar_matrizes(matriz1, matriz2)
   
    # Exibição da matriz resultante
    exibir_matriz(matriz_resultante, "Matriz Resultante")

# Executa o programa
if __name__ == "__main__":
    main()