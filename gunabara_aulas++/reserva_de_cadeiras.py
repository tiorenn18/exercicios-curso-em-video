import os
def limparTela():
  if os.name == 'nt': 
    os.system('cls')
  else: 
    os.system('clear')

cdr = ['B1','B2','B3','B4','B5','B6','B7','B8','B9','B10']
resp = ''
itemreservado = []

def removercadeira(a):
    global cdr
    match a:
        case 'B1':
            cdr.remove('B1') 
        case 'B2':
            cdr.remove('B2')
        case 'B3':
            cdr.remove('B3')
        case 'B4':
            cdr.remove('B4')
        case 'B5':
            cdr.remove('B5')
        case 'B6':
            cdr.remove('B6')
        case 'B7':
            cdr.remove('B7')
        case 'B8':
            cdr.remove('B8')
        case 'B9':
            cdr.remove('B9')
        case 'B10':
            cdr.remove('B10')

        case '':
            print('insira uma cadeira valida. ')

limparTela()

while True:
    print(' --------CADEIRAS-DISPONIVEIS-------- ')
    print(f'{cdr}')
    remove = str(input(' que cadeira quer reservar? '))

    if remove == 'B1' or 'B2' or 'B3' or 'B4' or 'B5' or 'B6' or 'B7' or 'B8' or 'B9' or 'B10':
        removercadeira(remove)
        itemreservado.append(remove)
        print(f'a cadeira {itemreservado} foi reservada')

    else:
        print('insira uma cadeira valida. ')

    resp = str(input('quer continuar reservando? [sim/nao]: '))
    limparTela()
    if resp == 'nao':
        print('Obrigado pela preferencia. tchauzinho ')
        break