"""17. Tipo de triángulo
Pide tres longitudes y determina si el triángulo es equilátero, isósceles o escaleno."""

l1 = float(input("Ingrese el primer lado: "))
l2 = float(input("Ingrese el segundo lado: "))
l3 = float(input("Ingrese el tercer lado: "))

if l1 == l2 and l2 == l3:
    print("Es un triángulo Equilátero\n")
elif (l1 == l2 and l3 != l1) or (l1 == l3 and l2 != l1) or (l3 == l2 and l1 != l3):
    print("Es un triángulo Isósceles\n")
else:
    print("Es un triángulo Escaleno\n")