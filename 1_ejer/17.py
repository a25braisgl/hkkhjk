km = float(input("DIme el número de kilómetros recorridos "))
consumo = float(input("DIme el consumo del coche "))
litro = float(input("Y el precio en litros de la gasolina "))
litros_totales = (km*consumo)/100
resu = litros_totales*litro
print(resu)

