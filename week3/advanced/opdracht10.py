print('Hoi! ik ga ja BMI uitrekenen!')

lengte = float(input('Wat is je lengte in meter:\n'))
gewicht = float(input('Wat is je gewicht in kg:\n'))

BMI = float(gewicht/(lengte*lengte))
print(f'Je BMI is: {BMI:.2f}')
if BMI > 0:
    if BMI <= 20:
        print('Je bent ondergewicht')
    elif BMI <= 25:
        print('Je bent een gezond gewicht')
    elif BMI <= 30:
        print('Je bent overgewicht')
    else:
        print('Je bent heel erg overgewicht')

else:
    print('Voer aub een geldig gewicht en lengte')

