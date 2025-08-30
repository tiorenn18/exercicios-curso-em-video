''' 44) Crie um algoritmo que leia o valor inicial da contagem, o valor final e o
incremento, mostrando em seguida todos os valores no intervalo:
Ex: Digite o primeiro Valor: 3
Digite o último Valor: 10
Digite o incremento: 2
Contagem: 3 5 7 9 Acabou! '''

print('------ CONTANDO ATÉ ')
print()

inicio = int(input('Digite o valor inicial da contagem: '))
final = int(input('Digite o valor final da contagem: '))
intervalo = int(input('Digite o intervalo de um valor ao outro: '))

while inicio <= final:
    print(f'{inicio:^2}', end='')
    inicio += intervalo
print('Acabou!')