''' 42) Faça um algoritmo que pergunte ao usuário um número inteiro e positivo
qualquer e mostre uma contagem até esse valor:
Ex: Digite um valor: 35
Contagem: 1 2 3 4 5 6 7 ... 33 34 35 Acabou! '''

i = 0
ic = int(input('Digite um valor (positivo) para contar até: '))

print()

while i < ic:
    print(f'{i+1}')
    i += 1
    
print()
print('Acabou!')