#Criando uma matriz 3x2 (3 linhas e 2 colunas)
matriz = [[0, 0], [0, 0], [0, 0]]

# Preenchendo a matriz com valores digitados
for linha in range(3):        # 3 linhas
    for coluna in range(2):   # 2 colunas
        matriz[linha][coluna] = int(input(f"Digite um valor para [{linha},{coluna}]: "))

# Mostrando a matriz formatada
print("\nMatriz 3x2 preenchida:")
for linha in range(3):
    for coluna in range(2):
        print(f"{matriz[linha][coluna]:^5}", end="")  # imprime cada valor centralizado
    print()  # quebra de linha no final de cada linha