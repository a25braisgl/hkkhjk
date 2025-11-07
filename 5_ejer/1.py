num1 = int(input("Introduce un número -D "))
num2 = int(input("Introduce otro número -D "))
try:
	division = num1//num2
	print(division)
except ZeroDivisionError:
	print("Error: No se puede dividir entre cero.")
except TypeError:
	print("Error: Entrada no válida, por favor introduce números")
