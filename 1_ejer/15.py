a = float(input("Introduce el valor de a: "))
b = float(input("Introduce el valor de b: "))
c = float(input("Introduce el valor de c: "))

d = b**2 - 4*a*c
x = d
for i in range(20):
    x = 0.5 * (x + d / x)
x1 = (-b + x) / (2 * a)
x2 = (-b - x) / (2 * a)

print("Las soluciones son:", x1, "y", x2)
