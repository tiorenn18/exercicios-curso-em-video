times = []
i = 0
n = len(times)

for i in range (3):
    time_nms = str(input('escreva o nome do time: '))
    times.append(time_nms)

for i in range (3):
    for j in range(3):
        if i < j:
            print(f'{times[i]} vs {times[j]}')
        if i > j:
            print(f'{times[i]} vs {times[j]}')