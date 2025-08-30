#0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377
num1 = 0
num2 = 1
proximonum = 0
i = 0

def fibonnaci (a,b,c):
    global num1,num2,proximonum
    print(f'{proximonum}')
    if c == 0:
        print(f'{b}')
        
    c = a + b
    a = b
    b = c

    num1 = a
    num2 = b
    proximonum = c

for i in range (14):
    fibonnaci(num1,num2,proximonum)