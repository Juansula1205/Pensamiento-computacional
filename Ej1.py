cine = 20000
descuento = 0.20
beneficio = 1000

input("Solo responda con numeros")
user1 = int(input("Usted es un estudiante?:  1:SI, 2:NO"))
user2 = int(input("Usted tiene cupen de CINE10?:  1:SI, 2:NO"))

Cndescuento = cine * descuento

if user1 == 1 and user2 == 1:
    print(f"Debe pagar {cine - Cndescuento - beneficio}")
elif user1 ==1 and user2 == 1:
    print(f"Debe pagar {cine}")
elif user1 == 1 and user2 == 2:
    print(f"Debe pagar {cine - Cndescuento}")
elif user1 == 2 and user2 == 1:
    print(F"Debe pagar {cine - beneficio}")
else:
    print("Ingrese un numero valido")


