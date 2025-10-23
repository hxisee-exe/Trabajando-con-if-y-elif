"""12. Clasificación de números
Pide al usuario tres números y determina si son todos positivos, todos negativos,
mixtos o si hay ceros."""

numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))
numero3 = int(input("Ingrese el tercer número: "))

if numero1 > 0 and numero2 > 0 and numero3 > 0:
    print("Todos positivos")
elif numero1 < 0 and numero2 < 0 and numero3 < 0:
    print("Todos negativos")
elif numero1 == 0 or numero2 == 0 or numero3 == 0:
    print("Hay ceros")
else: 
    print("Mixtos")