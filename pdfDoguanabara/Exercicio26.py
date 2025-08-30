''' 26) Escreva um algoritmo que leia dois números inteiros e compare-os, mostrando
na tela uma das mensagens abaixo:
 - O primeiro valor é o maior
 - O segundo valor é o maior
 - Não existe valor maior, os dois são iguais '''

numero1 = int(input('Digite um numero: '))
numero2 = int(input('Digite um numero: '))

if numero1 > numero2:
    print(f'O numero {numero1} é maior que o numero {numero2}')
elif numero2 > numero1:
    print(f'O numero {numero2} é maior que o numero {numero1}')
elif numero1 == numero2:
    print(f'Entre os numeros {numero1} e {numero2} Não existe valor maior, os dois são iguais')