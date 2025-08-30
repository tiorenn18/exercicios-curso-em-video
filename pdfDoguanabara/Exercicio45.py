'''45) O programa acima vai ter um problema quando digitarmos o primeiro valor
maior que o último. Resolva esse problema com um código que funcione em qualquer
situação.'''

print('------ CONTANDO ATÉ ')
print()

inicio = int(input('Digite o valor inicial da contagem: '))
final = int(input('Digite o valor final da contagem: '))
intervalo = int(input('Digite o intervalo de um valor ao outro: '))

if inicio > final:
    while inicio >= final:
        print(f'{inicio:^2}', end='')
        inicio -= intervalo
    print('[Acabou!]')
elif inicio < final:
    while inicio <= final :
        print(f'{inicio:^2}', end='')
        inicio += intervalo
    print('[Acabou!]')
else:
    while inicio == final:
        print(f'{inicio:^2}', end='')
        inicio += intervalo
    print('[Acabou!]')