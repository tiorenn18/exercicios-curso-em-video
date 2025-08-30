''' 16) [DESAFIO] Escreva um programa para calcular a redução do tempo de vida de um
fumante. Pergunte a quantidade de cigarros fumados por dias e quantos anos ele
já fumou. Considere que um fumante perde 10 min de vida a cada cigarro. Calcule
quantos dias de vida um fumante perderá e exiba o total em dias. '''

nome = str(input('Insira seu nome: '))
cigarrosFumados = int(input('Quantos cigarros por dia você fuma? '))
anosfumados = int(input('Há quantos anos você fuma? '))

tempo_perdido_por_dia = cigarrosFumados * 10
Tempo_Perdido_em_um_ano = tempo_perdido_por_dia * 365
Tempo_perdido_por_ano = Tempo_Perdido_em_um_ano * anosfumados
dias_perdidos_de_vida = (Tempo_perdido_por_ano / 60) / 24

print()
print(f'{nome} fuma {cigarrosFumados} Cigarros por dia durante {anosfumados} Anos')
print()
print(f'No total {nome} perdeu {dias_perdidos_de_vida:.1f} dias de vida.')