''' 87) Crie um programa que melhore o procedimento Gerador() da questão anterior
para que mostre uma mensagem personalizada, passada como parâmetro.
Ex: Ao chamar Gerador("Aprendendo Portugol") aparece:
+-------=======------+
 Aprendendo Portugol
+-------=======------+ '''

def gerador(a):
    print('+-----====-----+')
    print( f'{a}')
    print('+-----====-----+')

mensgam = str(input('Qual mensagem você gostaria de mostrar? '))
gerador(mensgam)