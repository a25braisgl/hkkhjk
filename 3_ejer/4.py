notas = 5
resu = 0
aprobado = 0
suspenso = 0
while notas<10 and notas>0:
    notas = float(input("Dime las notas de los examenes (para parar el programa introduce un numero más grande que el 10 o más pequeño que el 0 ----D)"))
    if notas<5:
        print("esta suspenso con nota de",notas)
        suspenso += 1
    else:
        print("esta aprobado con nota de",notas)
        aprobado += 1
print("Los alumnos suspensos han sido",suspenso,"y los aprobados han sido",aprobado)
    
