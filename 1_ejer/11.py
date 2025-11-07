salario_bruto = input("Dime tu salario bruto ")
IRPF = input("Dime tu IRPF ")
salario_bruto = int(salario_bruto)
IRPF = int(IRPF)
salario_neto = salario_bruto - (salario_bruto * IRPF)

print(salario_neto)