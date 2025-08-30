vet = []
i = 0
j = i + 1
aux = 0
for i in range (10):
    v = int(input(' digite um valor '))
    vet.append(v)

vet.sort(reverse=False)
print(f'{vet}')