print('------------------')
print('  Gremio x Inter  ')
print('------------------')

gols_gre = int(input('Quantos gols do gremio? '))
gols_intr = int(input('Quantos gols do internacional? '))
dif = gols_gre - gols_intr
status = ''

match dif:
    case _ if dif == 0:
        status = 'Empate'
    case _ if dif >= 1 and dif < 5:
        status = 'Jogo normal'
    case _:
        status = 'Goleada'

print('-----------------------------')
print(f'Diferença de gols: {dif}')
print(f'Status do jogo: {status}')
print('-----------------------------')