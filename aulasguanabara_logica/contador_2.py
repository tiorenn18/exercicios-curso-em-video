contador = 1
num = int(input('insira um numero para saber sua tabuada: '))
resp = 0

if num <=0:
    print (' insira um numero maior que zero ')
    exit()


while contador <= 10:
    resp = contador * num
    print(f'{contador} x {num} = {resp}')

    contador += 1


print('fim da tabuada . ')