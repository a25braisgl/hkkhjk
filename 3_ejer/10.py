menor = None

while True:
    entrada = input("Introduce un número (o 'fin' para terminar): ")
    if entrada == "fin":
        break
    
    numero = int(entrada)
    
    if menor is None or numero < menor:
        menor = numero

print("El número más pequeño es:", menor)
