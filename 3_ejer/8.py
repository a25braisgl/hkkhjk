numero = int(input("escribe un némero "))
cont = numero
calcula = float
resu = float
num1 = 1
num2 = 1
calcula =0
if numero >=1:
    while cont!=0:
        resu = num1/num2
        calcula += resu 
        num2 +=1
        cont -=1
    print(calcula)
else:
    print("no introduciste el número mas grande que uno")    