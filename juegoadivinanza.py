

import random

numero_secreto = random.randint(1,6)
cant_intentos = 0
cant_max_intentos = 3
adivinado = False

print("Bienvenido al Juego de Adivinanza")

while not adivinado:
    if not cant_intentos < cant_max_intentos:
        print("Game Over")
        break

    entrada = input("Introduce un numero del 1 al 19: ")
    numero= int(entrada)

    if numero == numero_secreto:
        print("Felicitaciones adivino el numero")
        adivinado= True
    elif numero < numero_secreto:
        print("El numero es mayor que el ingresado")
    else:
        print("El numero es menor al ingresado")

    cant_intentos += 1


