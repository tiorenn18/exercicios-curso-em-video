pr = int(input('qual o valor do produto? '))
taxa_pct = int(input('qual a porcentagem de taxa do produto? '))
taxa = (pr * taxa_pct) /100 
pr_com_taxa = pr + taxa

print(f'o valor do produto com o imposto atribuido ficaria de: R$ {pr_com_taxa:.2f}')