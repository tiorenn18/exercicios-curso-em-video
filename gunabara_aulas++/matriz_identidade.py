matrizidentidade = [ [0, 0, 0, 0], [0, 0, 0, 0 ], [0, 0, 0, 0 ], [0, 0, 0, 0]]

for l in range (4):
    for c in range (4):
        if l == c:
            matrizidentidade[l][c] = 1
        else:
            matrizidentidade[l][c] = 0

for l in range (4):
    for c in range (4):
        print(f'{matrizidentidade[l][c]:^5}', end='')
    print()