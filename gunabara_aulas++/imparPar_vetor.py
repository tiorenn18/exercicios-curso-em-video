n = []
i = 1
elemento = 0
totpar = 0
posicao_par = []

while i <= 6:

    elemento = int(input(f'digite o {i}° valor: '))
    n.append(elemento)

    if elemento % 2 == 0:
        totpar += 1
        posicao_par.append(i)

    i += 1

print(f'os valores sao: {n} e o total numeros pares é: {totpar} os numeros pares foram na posiçao: {posicao_par}')

