numero = int(input('quer contar até quanto? '))
quantidade = int(input('você quer contar de quanto em quanto? '))
contador = 0


while contador <= numero:
    print(f'contador:  {contador}')
    contador = contador + quantidade
print('terminei de contar')