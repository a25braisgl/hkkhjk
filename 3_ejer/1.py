n = int(input("Escribe un numero "))
contador = 1
resultado = 0
while n>0:
    resultado = contador + resultado
    contador += 1
    n -= 1
print(resultado)
