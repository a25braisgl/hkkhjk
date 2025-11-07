intentos = 0  

while True:
    intentos += 1
    entrada = input("Introduce un número entero positivo: ")
    
    try:
        numero = int(entrada)  
        if numero > 0:
            print(f"\n¡Correcto! Has introducido el número {numero}.")
            break  
        else:
            print("Error: el número debe ser positivo.\n")
    except ValueError:
        print("Error: debes introducir un número entero.\n")

print(f"Se realizaron {intentos} intento(s) hasta introducir un número válido.")
