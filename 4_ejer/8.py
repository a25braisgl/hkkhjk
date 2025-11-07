def calcular_nota_final(tareas, teorico, practico):
    return tareas * 0.15 + teorico * 0.20 + practico * 0.65

def obtener_calificacion(nota_final):
    if nota_final >= 9:
        return "Sobresaliente"
    elif nota_final >= 7:
        return "Notable"
    elif nota_final >= 6:
        return "Bien"
    elif nota_final >= 5:
        return "Suficiente"
    else:
        return "Insuficiente"


tareas = float(input("Introduce la nota de tareas (0-10): "))
teorico = float(input("Introduce la nota del examen teórico (0-10): "))
practico = float(input("Introduce la nota del examen práctico (0-10): "))

nota_final = calcular_nota_final(tareas, teorico, practico)
calificacion = obtener_calificacion(nota_final)

print("Tu nota final es: ",nota_final)
print("Calificación:", calificacion)
