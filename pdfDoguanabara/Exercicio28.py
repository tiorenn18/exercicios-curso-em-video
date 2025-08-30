''' 28) Faça um programa que leia a largura e o comprimento de um terreno
retangular, calculando e mostrando a sua área em m². O programa também
devemostrar a classificação desse terreno, de acordo com a lista abaixo:
 - Abaixo de 100m² = TERRENO POPULAR
 - Entre 100m² e 500m² = TERRENO MASTER
 - Acima de 500m² = TERRENO VIP '''

largura = float(input('Largura do terreno em metros: '))
comprimento = float(input('Comprimento do terreno em metros: '))
area = largura * comprimento

print()

if area < 100:
    print(f'O terreno tem {area}m² e se classifica como terreno popular.')
elif area >= 100 and area <= 500:
    print(f'O terreno tem {area}m² e se classifica como terreno master.')
elif area > 500:
    print(f'O terreno tem {area}m² e se classifica Terreno VIP.')
