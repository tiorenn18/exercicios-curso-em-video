'''34) O Índice de Massa Corpórea (IMC) é um valor calculado baseado na altura e no
peso de uma pessoa. De acordo com o valor do IMC, podemos classificar o
indivíduo dentro de certas faixas.
 - abaixo de 18.5: Abaixo do peso
 - entre 18.5 e 25: Peso ideal
 - entre 25 e 30: Sobrepeso
 - entre 30 e 40: Obesidade
 - acima de 40: Obseidade mórbida
Obs: O IMC é calculado pela expressão peso/altura² (peso dividido pelo quadrado da altura) '''

altura = float(input('Qual sua altura em metros: '))
peso = float(input('Quanto você kgs voce pesa? '))
imc = peso / (altura ** 2)

print()

if imc < 18.5:
    print(f'Seu imc é de: {imc:.2f} e você está abaixo do peso.')
elif imc >= 18.5 and imc <= 25:
    print(f'Seu imc é de: {imc:.2f} e você está no seu peso ideal.')
elif imc > 25 and imc < 30:
    print(f'Seu imc é de: {imc:.2f} e você está com sobrepeso.')
elif imc >= 30 and imc <= 40:
    print(f'Seu imc é de: {imc:.2f} e você está com obesidade.')
elif imc > 40:
    print(f'Seu imc é de {imc:.2f} E você está com obesidade mórbida.')    