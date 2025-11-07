def login(usuario: str, contrasinal: str) -> bool:
    return usuario == "python" and contrasinal == "pip"

while True:
    print("LOGIN")
    usuario = input("Escribe un nombre de usuario ->  ")
    contrasinal = input("Escribe una contraseña ->  ")
    if login(usuario,contrasinal):
        print("logeado con exito")
        break
    else:
        print("vuelve a registrarte")
        print("- - - - - - - - - - -")
