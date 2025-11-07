a = int(input("Introduce un número  "))
b = int(input("Introduce otro número  "))
a2 = 0
b2 = 0
if a<b:
    while a<b:
        if a%2==0:
            print(a)
            a +=2
        else:
            a +=1
elif b<a:
    a2 += b
    b2 += a
    while a2<b2:
        if a2%2==0:
            print(a2)
            a2 +=2
        else:
            a2 +=1
elif a==b:
    print("error")
    