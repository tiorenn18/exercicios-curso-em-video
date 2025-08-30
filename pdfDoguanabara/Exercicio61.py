''' 61) Crie um programa que mostre na tela a seguinte contagem, usando a estrutura
“faça enquanto”
0 3 6 9 12 15 18 21 24 27 30 Acabou! '''

i = 0

while True:
    while i <= 30:
        print(f'{i:^5}', end='')
        i += 3
    if i > 30:
        break
print('\n Acabou!')