# 0, 1, 1, 2, 3, 5, 8, 13

primeiroNumero = 0
segundoNumero = 1 
i = 0
numeroSeguinte = 0

for i in range (14):
    print(f'{numeroSeguinte}')
    if numeroSeguinte == 0:
        print(f'{segundoNumero}')
        
    numeroSeguinte = primeiroNumero + segundoNumero
    primeiroNumero = segundoNumero
    segundoNumero = numeroSeguinte
    
    