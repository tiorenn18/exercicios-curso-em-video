''' 56) Crie um programa que leia vários números pelo teclado e mostre no final o
somatório entre eles.
Obs: O programa será interrompido quando o número 1111 for digitado '''

soma = 0
num = 0

while True:
    while num != 1111:
        print('Caso queira interomper a soma digite [1111]')
        print()

        num = int(input('Digite um valor para somar com o proximo: '))
        print()
        
        soma += num
    if num == 1111:
        break
print(f'A soma total dos numeros é: {soma - 1111}')