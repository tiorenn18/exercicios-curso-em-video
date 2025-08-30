num1 = 0
num2 = 1
num3 = 0
i = 3

def fibonnaci (a,b,c):
    global num1,num2
    num3 = num1 + num2
    num1 = num2
    num2 = num3
    return num3

print(f'{num1}')
print(f'{num2}')

while i <= 15:
    num3 = fibonnaci(num1,num2,num3) 
    print(f'{num3}')
    i += 1

