# Recorremos los números del 1 al 1000 (el 1001 no se incluye la i es una nomenclatura para representar la variable que actua como iterador del bucle)
for i in range(1, 1001):

    # Si el número es divisible tanto por 3 como por 5
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")  # Imprime "FizzBuzz"

    # Si el número solo es divisible por 3
    elif i % 3 == 0:
        print("Fizz")  # Imprime "Fizz"

    # Si el número solo es divisible por 5
    elif i % 5 == 0:
        print("Buzz")  # Imprime "Buzz"

    # Si no es divisible ni por 3 ni por 5
    else:
        print(i)  # Imprime el número tal cual

