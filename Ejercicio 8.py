"""8. Número mayor entre dos
Pide al usuario que ingrese dos números y determina cuál es el mayor o si son
iguales."""

numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))

if numero1 > numero2:
    print("El primer número es mayor")
elif numero1 < numero2:
    print("El segundo número es mayor")
else:
    print("Son iguales")
    