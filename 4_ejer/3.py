def comprobar_bisiesto(ano: int) -> bool:
    if ano%4==0:
        return True
    if ano%400==0:
        return True
    else:
        return False



# Pedimos el año
ano = int(input("Indica un año: "))


# Comprobamos que sea mayor que 0
if ano <= 0:
    print("Error")
else:
    bisiesto = comprobar_bisiesto(ano)
    if bisiesto:
        print("Bisiesto")
    else:
        print("No bisiesto")