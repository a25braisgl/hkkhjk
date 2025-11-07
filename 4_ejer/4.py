def discriminante(a: float, b: float, c: float) -> float:
    return b**2 - 4*a*c


def numero_soluciones(a: float, b: float, c: float) -> int:
    d = discriminante(a, b, c)
    if d > 0:
        return 2
    elif d == 0:
        return 1
    else:
        return 0


def solucion_unica(a: float, b: float) -> float:
    return -b / (2 * a)


def calcula_dos_soluciones(a: float, b: float, c: float) -> (float, float):
    d = discriminante(a, b, c)
    x1 = (-b + d**0.5) / (2 * a)
    x2 = (-b - d**0.5) / (2 * a)
    return x1, x2



print("Ecuación de segundo grado: ax² + bx + c = 0")
a = float(input("Introduce el valor de a: "))
b = float(input("Introduce el valor de b: "))
c = float(input("Introduce el valor de c: "))

if a == 0:
    print("No es una ecuación de segundo grado (a no puede ser 0).")
    return

n_sol = numero_soluciones(a, b, c)

if n_sol == 2:
    x1, x2 = calcula_dos_soluciones(a, b, c)
    print(f"La ecuación tiene dos soluciones reales: x₁ = {x1:.3f}, x₂ = {x2:.3f}")
elif n_sol == 1:
    x = solucion_unica(a, b)
    print(f"La ecuación tiene una única solución: x = {x:.3f}")
else:
    print("La ecuación no tiene soluciones reales.")



