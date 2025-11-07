import math


print("Ecuación de segundo grado: ax² + bx + c = 0")
a = float(input("Introduce el valor de a: "))
b = float(input("Introduce el valor de b: "))
c = float(input("Introduce el valor de c: "))


discriminante = b**2 - 4*a*c


if a == 0:
    
    if b == 0:
        print("No hay solución (no es una ecuación válida).")
    else:
        x = -c / b
        print(f"Es una ecuación lineal. Solución única: x = {x}")
else:
    if discriminante > 0:
        x1 = (-b + math.sqrt(discriminante)) / (2*a)
        x2 = (-b - math.sqrt(discriminante)) / (2*a)
        print(f"Dos soluciones reales: x₁ = {x1}, x₂ = {x2}")
    elif discriminante == 0:
        x = -b / (2*a)
        print(f"Una solución real doble: x = {x}")
    else:
        parte_real = -b / (2*a)
        parte_imaginaria = math.sqrt(-discriminante) / (2*a)
        print(f"No hay soluciones reales.")
        print(f"Soluciones complejas: x₁ = {parte_real} + {parte_imaginaria}i, x₂ = {parte_real} - {parte_imaginaria}i")
