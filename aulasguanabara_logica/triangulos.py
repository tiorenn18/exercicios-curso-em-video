l1 = float(input('primeiro lado: '))
l2 = float(input('segundo lado: '))
l3 = float(input('terceiro lado: '))
tr = float(l1 + l2 > l3) and (l2 + l1 > l3) and (l3 + l2 > l1) and (l3 + l1 > l2)

if tr:
    print('é um triangulo')
    print('pode ser um triangulo: ')

    eq = (l1 == l2)and(l2 == l3)
    es = (l1 != l2)and(l2 != l3) and (l1 != l3)
    iso = (l1 == l2 and l2 != l3) or (l2 == l3 and l2 != l1) or (l3 == l1 and l1 != l2)
    
    print('triangulo equilatero:',eq)
    print('triangulo escaleno:',es)
    print('triangulo isósceles:',iso)
else:
    print('não é um triangulo')
    exit()
