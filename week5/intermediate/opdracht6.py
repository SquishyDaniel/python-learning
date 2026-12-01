getallen = [2, 6, 10, 14, 18]
array = getallen[0]

for i in range(1, len(getallen)):
    if getallen[i] > array:
        array = getallen[i]

print(array)