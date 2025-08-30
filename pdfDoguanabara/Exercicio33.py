''' 33) Escreva um programa para aprovar ou não o empréstimo bancário para a compra
de uma casa. O programa vai perguntar o valor da casa, o salário do comprador e
em quantos anos ele vai pagar. Calcule o valor da prestação mensal, sabendo que
ela não pode exceder 30% do salário ou então o empréstimo será negado. '''

print('------EMPRESTIMO-BANCARIO------')
print()

valorDaCasa = float(input('Qual o valor do imovel: '))
Anos = int(input('em quantos anos você quer quitar o imovel: '))
Salario = float(input('Qual seu salario? '))
meses = Anos * 12
emprestimo = valorDaCasa / meses

print()
if emprestimo < (Salario * 0.30):
    print(f'Seu emprestimo foi permitido, Sua parcela ficou de {emprestimo:.2f}')
elif emprestimo > (Salario * 0.30):
    print('Infelizmente seu emprestimo não foi permitido.')