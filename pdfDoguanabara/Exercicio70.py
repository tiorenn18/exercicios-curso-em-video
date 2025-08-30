''' 70) [DESAFIO] Faça um programa que mostre os 10 primeiros elementos da Sequência
de Fibonacci: 1 1 2 3 5 8 13 21... '''

num1 = 0
num2 = 1
proximonum = 0

print(f'{num1}')
print(f'{num2}')
for i in range (1,10):
    proximonum = num1 + num2
    num1 = num2
    num2 = proximonum
    print(f'{proximonum}')