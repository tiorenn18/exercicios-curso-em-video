sexo = ''
idade = 0
cor_cabelo = 0
h_castanho = 0
m_loira = 0 
resposta = ''

while True:
    print('-----seletor-de-pessoas-----')

    sexo = str(input('Qual o sexo? [h/m]: '))
    idade = int(input('Qual é a idade: '))
    
    print('----qual-a-cor-do-cabelo-?----')
    print('[1] castanho')
    print('[2] preto')
    print('[3] ruivo')
    print('[4] loiro')
    print('------------------------------')
    
    cor_cabelo = int(input(''))

    if sexo == 'h' and idade >= 18 and cor_cabelo == 1:
        h_castanho += 1

    if sexo == 'm' and idade >= 25 and idade <= 30 and cor_cabelo == 4:
        m_loira += 1

    print(' você quer continuar? [sim/nao]')
    resposta = str(input(''))

    if resposta == 'nao':
        break

print(f'o total de homens com + 18 anos de idade e com cabelo castanho é = {h_castanho}')
print(f'o total de mulheres entre 25 e 30 anos loiras é igual = {m_loira}')