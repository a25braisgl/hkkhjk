
def calcular_salario_bruto(horas_dia, tarifa_hora):
    DIAS_LABORABLES = 22
    salario_bruto = horas_dia * tarifa_hora * DIAS_LABORABLES
    return salario_bruto


def calcular_salario_neto(salario_bruto, irpf):
    salario_neto = salario_bruto * (1 - irpf / 100)
    return salario_neto


horas_dia = float(input("Introduce las horas trabajadas al día: "))
tarifa_hora = float(input("Introduce los euros por cada hora de trabajo: "))
tipo_tarifa = input("¿La tarifa es 'bruto' o 'neto'? ")

if tipo_tarifa == "bruto":
    irpf = float(input("Introduce el IRPF (porcentaje): "))
    salario_bruto = calcular_salario_bruto(horas_dia, tarifa_hora)
    salario_neto = calcular_salario_neto(salario_bruto, irpf)
elif tipo_tarifa == "neto":
    salario_neto = calcular_salario_bruto(horas_dia, tarifa_hora)
else:
    print("Tipo de tarifa no válido.")
    exit()

print("El salario mensual neto es:" ,salario_neto, "€")
