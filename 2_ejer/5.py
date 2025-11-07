nu1 = int(input("Escribe un número "))
nu2 = int(input("Escribe otro número "))
nu3 = int(input("Escribe otro más número "))



if nu1 == nu2 :
    print("error")
elif nu2== nu3:
    print("error")
elif nu3 == nu1:
    print("error")
else:
    if nu1>nu2>nu3:
        print("el menor es",nu3)
    elif nu1>nu2<nu3:
        print("el menor es",nu2)
    elif nu1<nu2<nu3:
        print("el menor es",nu1)

