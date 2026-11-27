print('Noem een getal en ik zal zeggen of het tussen de 1 en de 10 ligt!')

nummer = input()

if int(nummer) > 1 and int(nummer) < 10:
    print('Je getal is tussen de 1 en de 10!')
else:
    print('Je getal ligt niet tussen de 1 en de 10 >:(')