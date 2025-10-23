"""13. Verificación de año bisiesto
Solicita al usuario un año y determina si es bisiesto o no. (Es bisiesto si es divisible
por 4, pero no por 100, salvo que también sea divisible por 400)."""

año = int(input("Ingrese un año: "))

if año % 4 == 0:
    if año % 400 == 0:
        print("Es Bisiesto\n")
    elif año % 100 == 0:
        print("No es Bisiesto\n")
    else:
        print("Es Bisiesto\n")
else:
    print("No es Bisiesto\n")                                                                                                                                                                    


                                               