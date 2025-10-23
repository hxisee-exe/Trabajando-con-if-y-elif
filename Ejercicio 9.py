"""9. Mayor entre tres números
Pide al usuario tres números y muestra el mayor de ellos."""

numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))
numero3 = int(input("Ingrese el tercer número: "))

if numero1 > numero2:
    if numero1 > numero3:
        print("El mayor es el primer número")
    else:
        print("El mayor es el tercer número")

elif numero2 > numero3:
    print("El mayor es el segundo número")
else:
    print("El mayor es el tercer número")
        

