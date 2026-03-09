cels = int(input("Ingrese una temperatura: "))

temp = (cels * 9/5) + 32

print(f"Su temperatura en fahrenheit es: {temp}")

if cels < 15:
    print("El clima está frio")
elif cels >= 15 and cels <= 25:
    print("El clima está agradable")
else:
    print("El clima está caliente")