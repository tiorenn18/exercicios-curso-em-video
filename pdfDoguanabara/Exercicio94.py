''' 94) [DESAFIO] Desenvolva um aplicativo que tenha um procedimento chamado
Fibonacci() que recebe um único valor inteiro como parâmetro, indicando quantos
termos da sequência serão mostrados na tela. O seu procedimento deve receber
esse valor e mostrar a quantidade de elementos solicitados.
Obs: Use os exercícios 70 e 75 para te ajudar na solução
Ex:
Fibonacci(5) vai gerar 1 >> 1 >> 2 >> 3 >> 5 >> FIM
Fibonacci(9) vai gerar 1 >> 1 >> 2 >> 3 >> 5 >> 8 >> 13 >> 21 >> 34 >> FIM '''

def fibonacci(a):
    num1 = 0
    num2 = 1
    proximonum = 0 
    print(f'{num1:^5}', end='>>')
    print(f'{num2:^5}', end='>>')
    for i in range (a-2):
        proximonum = num1 + num2
        num1 = num2 
        num2 = proximonum
        print(f'{proximonum:^5}', end='>>')
    print(' FIM ')    

termos = int(input('Quantos termos da sequencia você quer? '))
fibonacci (termos)