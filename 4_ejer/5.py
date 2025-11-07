def euros_to_libras(euros: float) -> float:
    return euros * 0.86


def libras_to_euros(libras: float) -> float:
    return libras / 0.86



while True:
    print("\n--- Conversor de Divisas ---")
    print("1. Convertir de Euros (EUR) a Libras (GBP)")
    print("2. Convertir de Libras (GBP) a Euros (EUR)")
    print("3. Salir")

    opcion = input("Selecciona una opción (1-3): ")

    if opcion == "1":
        euros = float(input("Introduce la cantidad en euros: "))
        libras = euros_to_libras(euros)
        print(euros, "EUR son", libras, "GBP")

    elif opcion == "2":
        libras = float(input("Introduce la cantidad en libras: "))
        euros = libras_to_euros(libras)
        print(libras, "GBP son", euros, "EUR")

    elif opcion == "3":
        print("Gracias por usar el conversor. ¡Hasta luego!")
        break

    else:
        print("Opción no válida. Intenta de nuevo.")
