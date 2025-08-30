import os
def limparTela():
  if os.name == 'nt': 
    os.system('cls')
  else: 
    os.system('clear')

nome = ''
i = 0
soC = []
tot = 0

while i < 5:
    nome = str(input('digite o nome: '))
    if nome[0] == 'c':
        tot += 1
        soC.append(nome)
    i += 1

limparTela()
print(' listagem final ')

for i in range (tot):
    print(f'{soC[i]}')