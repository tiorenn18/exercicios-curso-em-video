''' 35) Uma empresa de: R$ aluguel de: R$ carros precisa cobrar pelos seus serviços. O
aluguel de: R$ um carro custa R$90 por dia para carro popular e R$150 por dia para
carro de: R$ luxo. Além disso, o cliente paga por Km percorrido. Faça um programa
que leia o tipo de: R$ carro alugado (popular ou luxo), quantos dias de: R$ aluguel e
quantos Km foram percorridos. No final mostre o preço a ser pago de: R$ acordo com a
tabela a seguir:
 - Carros populares (aluguel de: R$ R$90 por dia)
 - Até 100Km percorridos: R$0,20 por Km
 - Acima de: R$ 100Km percorridos: R$0,10 por Km
 - Carros de: R$ luxo (aluguel de: R$ R$150 por dia)
 - Até 200Km percorridos: R$0,30 por Km
 - Acima de: R$ 200Km percorridos: R$0,25 por Km '''

print('=====ALUGUEL=DE=VEICULOS=====')
print()

carro = str(input('Que carro você gostaria de: alugar? [popular/luxo]: '))
dias = int(input('Dias de aluguel: '))
distancia = float(input('Distancia que você percorrerá: '))

print()
if carro == 'popular' and distancia <= 100:
    valor = (dias * 90) + (distancia * 0.20 )
    print(f'Seu aluguel ficará pelo valor de: R$ {valor}')
elif carro == 'popular' and distancia > 100:
    valor = (dias * 90) + (distancia * 0.10 )
    print(f'Seu aluguel ficará pelo valor de: R$ {valor}')
elif carro == 'luxo' and distancia <= 100:
    valor = (dias * 150) + (distancia * 0.30)
    print(f'Seu aluguel ficará pelo valor de: R$ {valor}')
elif carro == 'luxo' and distancia > 100:
    valor = (dias * 150) + (distancia * 0.25)
    print(f'Seu aluguel ficará pelo valor de: R$ {valor}')
