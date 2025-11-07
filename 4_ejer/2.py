def comprobar_valores_iguales(numero1: int, numero2: int, numero3: int) -> bool:
    if numero1==numero2 or numero2==numero3 or numero1==numero3:
        return True
    else:
        return False

def fcalcular_menor_numero(numero1: int, numero2: int, numero3: int) -> int:    
    menor = numero1
    if numero2 < menor:
        menor = numero2
    if numero3 < menor:
        menor = numero3
    return menor


# Pedimos el primer número
numero1 = int(input("(1) Ingrese un numero: "))
numero2 = int(input("(2) Ingrese un numero: "))
numero3 = int(input("(3) Ingrese un numero: "))

# Comprobamos si son iguales los números
son_iguales = comprobar_valores_iguales(numero1, numero2, numero3)

# Si son iguales no hacemos nada
if son_iguales:
    print("Error")

# Si son distintos, calculamos el menor de los tres números
else:
    menor = calcular_menor_numero(numero1, numero2, numero3)
    print(menor)