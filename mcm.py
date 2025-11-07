
# -*- coding: utf-8 -*-

def calcular_mcm(num1, num2):
    """
    Calcula el mínimo común múltiplo (MCM) de dos números.

    Args:
        num1 (int): El primer número.
        num2 (int): El segundo número.

    Returns:
        int: El mínimo común múltiplo de num1 y num2.
    """
    # Asegurarnos de que los números no son cero
    if num1 == 0 or num2 == 0:
        return 0

    # El MCM debe ser al menos tan grande como el mayor de los dos números
    mayor = max(num1, num2)
    mcm = mayor

    # Bucle infinito que se detendrá cuando encontremos el MCM
    while True:
        if mcm % num1 == 0 and mcm % num2 == 0:
            return mcm
        mcm += mayor

def main():
    """
    Función principal que solicita los números al usuario y muestra el MCM.
    """
    try:
        numero1 = int(input("Introduce el primer número entero: "))
        numero2 = int(input("Introduce el segundo número entero: "))

        if numero1 < 0 or numero2 < 0:
            print("Por favor, introduce números enteros no negativos.")
            return

        resultado = calcular_mcm(numero1, numero2)

        if resultado == 0:
            print("El MCM de 0 y cualquier otro número es 0.")
        else:
            print(f"El mínimo común múltiplo de {numero1} y {numero2} es: {resultado}")

    except ValueError:
        print("Entrada no válida. Por favor, introduce solo números enteros.")
    except Exception as e:
        print(f"Ha ocurrido un error inesperado: {e}")

if __name__ == "__main__":
    main()
