nummer_range = range(0,10)

for i in nummer_range:
    i += 1
    for j in nummer_range:
        j += 1

        print(f"{i} * {j} = {i*j}\t", end="")
    print()

