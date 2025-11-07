
horas_dia = float(input("Introduce las horas trabajadas al día: "))
euros_hora = float(input("Introduce los euros por hora: "))
tipo_tarifa = input("¿La tarifa es en 'bruto' o en 'neto'? ")

dias_mes = 22

salario_mensual = horas_dia * euros_hora * dias_mes

if tipo_tarifa == "bruto":
    irpf = float(input("Introduce el porcentaje de IRPF (%): "))
    salario_neto = salario_mensual * (1 - irpf / 100)
    print("Tu salario mensual bruto es:" ,salario_mensual, "€")
    print("Con un IRPF del ",irpf, "tu salario neto mensual es:", salario_neto, "€")
elif tipo_tarifa == "neto":
    print("Tu salario mensual neto es:" ,salario_mensual, "€")
else:
    print("Error: debes escribir 'bruto' o 'neto' correctamente.")





