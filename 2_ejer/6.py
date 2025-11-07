num1 = int(input("Escribe un número "))
num2 = int(input("Escribe otro número "))

if  num1>=num2:
    num1//num2 == 0
    print("El numero",num1,"se puede dividir entre",num2)
elif num2>num1: 
    num2//num1 == 0
    print("El numero",num2,"se puede dividir entre",num1)
else:
    print("No se puede dividir")