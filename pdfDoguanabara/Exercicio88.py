''' 88) Crie um programa que melhore o procedimento Gerador() da questão anterior
para que mostre uma mensagem vário
Ex: Ao chamar Gerador("Aprendendo Portugol", 4) aparece:
+-------=======------+
 Aprendendo Portugol
 Aprendendo Portugol
 Aprendendo Portugol
 Aprendendo Portugol
+-------=======------+ '''

def gerador (a,b):
    print('+-----====-----+')
    for i in range (b):
        print( f'{a}')
    print('+-----====-----+')

mensgam = str(input('Qual mensagem você gostaria de mostrar? '))
numeros = int(input('Quantas vezes quer repetir a mensagem? '))
gerador(mensgam,numeros)