import random

matriz = [ [0, 0, 0, 0], [0, 0, 0, 0 ], [0, 0, 0, 0 ], [0, 0, 0, 0]]
Soma_diagonais = 0 
produto_2linha = 1
maior_3colun = 0
for l in range (4):
    for c in range (4):
        matriz[l][c] = random.randint(1,14) 

        # matriz[l][c] = int(input(f'digite um valor para: [{l},{c}]: '))
        if l == c:
            Soma_diagonais = Soma_diagonais + matriz[l][c]
        print(f'{matriz[l][c]:^5}', end='')
        if l == 1:
            produto_2linha = produto_2linha * matriz[1][c]
        if maior_3colun < matriz[l][2]:
            maior_3colun = matriz[l][c]
        
    print()

#for l in range (4):
    #for c in range (4):
       #print(f'{matriz[l][c]:^5}', end='')
        #produto_2linha = produto_2linha * matriz[1][c]
    #print()

print()
print(f'A soma dos valores da diagonal principal é = {Soma_diagonais}')
print(f'O produto da segunda linha é = {produto_2linha}')
print(f'O maior numero da terceira coluna é : {maior_3colun}')