peso = float(input('escreva o quanto você pesa: '))
altura = float(input('me fale qual sua altura: '))
imc = peso / (altura ** 2)

match imc:
    case _ if imc < 17:
        print(f'Seu imc é de: {imc:.2f} e você está muito abaixo do peso.')
    case _ if imc >= 17 and imc < 18.5:
        print(f'Seu imc é de: {imc:.2f} e você está abaixo do peso ideal')
    case _ if imc >= 18.5 and imc < 25:
        print(f'Seu imc é de: {imc:.2f} e você está no seu peso ideal.')
    case _ if imc >= 25 and imc < 30:
        print(f'Seu imc é de: {imc:.2f} e você está com sobrepeso.')
    case _ if imc >= 30 and imc < 35:
        print(f'Seu imc é de: {imc:.2f} e você está com obesidade.')
    case _ if imc >= 35 and imc < 40:
        print(f'Seu imc é de: {imc:.2f} e você está com obesidade severa.')
    case _:
        print(f'Seu imc{imc:.2f} e você está com obesidade mórbida.')