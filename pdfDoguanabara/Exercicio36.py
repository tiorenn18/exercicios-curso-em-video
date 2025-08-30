''' 36) Um programa de vida saudável quer dar pontos atividades físicas que podem
ser trocados por dinheiro. O sistema funciona assim:
 - Cada hora de atividade física no mês vale pontos
 - até 10h de atividade no mês: ganha 2 pontos por hora
 - de 10h até 20h de atividade no mês: ganha 5 pontos por hora
 - acima de 20h de atividade no mês: ganha 10 pontos por hora
 - A cada ponto ganho, o cliente fatura R$0,05 (5 centavos)
Faça um programa que leia quantas horas de atividade uma pessoa teve por mês,
calcule e mostre quantos pontos ela teve e quanto dinheiro ela conseguiu ganhar. '''

print('--Atividade fisica hoje--')
print()

atividaHr = int(input('Quantas horas de atividade fisica você pratica diariamente: '))
atividaMes = atividaHr * 30

print()

if atividaMes > 0 and atividaMes < 10:
    pontos = atividaMes * 2
    valor = pontos * 0.05
    print(f'Você praticou {atividaMes} horas de atividade fisica este mês e isso te retornou: R$ {valor}')
elif atividaMes >= 10 and atividaMes <= 20:
    pontos = atividaMes * 5
    valor = pontos * 0.05
    print(f'Você praticou {atividaMes} horas de atividade fisica este mês e isso te retornou: R$ {valor}')
elif atividaMes > 20:
    pontos = atividaMes * 10
    valor = pontos * 0.05
    print(f'Você praticou {atividaMes} horas de atividade fisica este mês e isso te retornou: R$ {valor}')
else:
    print('Você nao treinou este mês, logo nao ganhou nenhuma remuneraçao pelo seu esforço')