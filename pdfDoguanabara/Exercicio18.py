''' 18) Faça um programa que leia o ano de nascimento de uma pessoa, calcule a idade
dela e depois mostre se ela pode ou não votar. '''

ano_nascimento = int(input('Em que ano você nasceu? '))
idade = 2025 - ano_nascimento

if idade >= 16:
    print(f'Você Tem {idade} anos e pode votar.')
else: 
    print(f'Você é jovem demais para votar.')