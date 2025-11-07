teclado =int(input("introduce un número "))
contador = teclado
numero2 = teclado
calculo =0
total =1
while contador!=0:
    total *=numero2
    print(total)
    numero2-=1
    contador -=1
