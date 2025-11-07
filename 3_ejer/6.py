n = int(input("Esribe un número -D"))
a1= n
a2 = n
a3 = n
a4 = n
contador = 1
resusuma = 0
resultado = 0
contadorapartado4 = 0
if 1<=n:
    print("Numeros pares")
    while 1<=a1:
        if a1%2==0:
            print(a1)
            a1 -=2
        else:
            a1 -=1
    print("numeros impares")
    while 1<=a3:
        if a3%2!=0 :
            print(a3)
            a3 -=2
        else:
            a3 -=1
    print("suma de números enre el 1 y N")
    while 1<=a2:
        resultado = contador+resultado
        contador += 1
        a2 +=-1
        resultadosu = a2
    print("el resultado de 1 hasta ",n, " es ",resultado)
    print("media de números pares")
    while 1<=a4:
        if a4%2==0:
            resusuma +=a4 
            contadorapartado4 +=1
            a4 -=2
        else:
            a4 -=1
    resultado = resusuma / contadorapartado4
    print("la media es",resultado)

    
else:
    print("tiene que ser mayor que 1")

