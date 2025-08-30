''' 93) Faça um programa que tenha um procedimento chamado Contador() que recebe
três valores como parâmetro: o início, o fim e o incremento de uma contagem. O
programa principal deve solicitar a digitação desses valores e passá-los ao
procedimento, que vai mostrar a contagem na tela. '''

def contador(a,b,c):
    for i in range (a,b + 1,c):
        print(f'{i:^5}', end='>>')
    print(' Fim ')

inicio = int(input('o valor que vai iniciar nosso contador: '))
fim = int(input('O valor que o contador vai chegar: '))
intervalo = int(input('Intervalo de um numero para o outro sera de: '))

contador(inicio,fim,intervalo)