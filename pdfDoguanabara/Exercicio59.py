''' 59) Crie um programa que leia o sexo e a idade de várias pessoas. O programa vai
perguntar se o usuário quer continuar ou não a cada pessoa. No final, mostre:
a) qual é a maior idade lida
b) quantos homens foram cadastrados
c) qual é a idade da mulher mais jovem
d) qual é a média de idade entre os homens '''

sexo = ''
idade = 0
idadem = 0
resp = ''
maiorIdade = 0
homens = 0
mulheres = 0
somah = 0
mulherJovem = 0
i = 0

while True:
    while resp != 'n':
        idade = int(input(f'Qual a idade da pessoa [{i+1}]: '))

        if mulherJovem == 0:
            mulherJovem = idadem

        sexo = str(input('Qual o sexo desta pessoa? [h/m]: '))
        i += 1
        if idade > maiorIdade:
            maiorIdade = idade
        if sexo == 'h':
            homens += 1
            somah += idade
        if sexo == 'm':
            idadem = idade
            mulheres += 1 
            if mulherJovem == 0:
                mulherJovem = idadem
            if idadem < mulherJovem:
                mulherJovem = idadem

        print()

        resp = str(input('Você quer continuar? [s/n]: '))

        print()

    if resp == 'n':
        break

media = somah / homens

print()
print('-------- INFORMAÇÕES')
print(f'Maior idade lida: {maiorIdade} anos.')
print()
print(f'Ao todo foram cadastrados {homens} homens. ')
print()
print(f'Ao todo foram cadastrados {mulheres} homens. ')
print()
print(f'A mulher mais jovem tem: {mulherJovem} anos.')
print()
print(f'A idade media dos homens é de {media}')