def comprobar_par(numero: int) -> bool:
    return numero % 2 == 0


# Pedimos un número
numero = int(input("Ingrese un numero: "))

# Comprobamos con la función si es par el número que se le pasa por argumento
es_par = comprobar_par(numero)

if es_par:
    print("Par")
else:
    print("Impar")
