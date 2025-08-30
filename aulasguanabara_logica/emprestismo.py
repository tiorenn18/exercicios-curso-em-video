emprestimo = int(input('qual o valor do emprestimo? '))
juros = int(input('quanto é a porcentagem de juros? '))
valor_jr = (emprestimo * juros) / 100
valor_total = emprestimo + valor_jr
parcelas = int(input('gostaria de fazer em quantas parcelas? '))
valor_parcela = valor_total / parcelas

print(f'o valor total fica de: R$ {valor_total:.2f}')
print(f'ficará as parcelas no valor de: R$ {valor_parcela:.2f}')