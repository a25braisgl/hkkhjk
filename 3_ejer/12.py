import random

numero_secreto = random.randint(1, 25)
print("Introduce cualquier número para generar el secreto: ") 
intentos = 0

print("¡Adivina el número entre 1 y 25!")

while True:
    intentos += 1
    intento = int(input("Introduce un número: "))
    
    if intento == numero_secreto:
        if intentos < 5:
            print("¡Has ganado!")
        else:
            print("Has acertado, pero has perdido.")
        break
    elif intento < numero_secreto:
        print("El número es mayor.")
    else:
        print("El número es menor.")
