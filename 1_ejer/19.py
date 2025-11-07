num1 = int(input("DIme el numero de la primera nota= "))
num2 = int(input("DIme el numero de la segunda= "))
num3 = int(input("DIme el numero de la tercera= "))
resu1 = num1%15
resu2 = num2%20
resu3 = num3&65
resu = ((num1+num2+num3)/3)
print(resu)