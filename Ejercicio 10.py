"""10. Clasificación de ángulos
Solicita al usuario el valor de un ángulo en grados y determina si es agudo (<90°),
recto (90°), obtuso (>90° y <180°) o llano (180°)."""

grados = int(input("Ingrese el valor del ángulo: "))

if grados < 90:
    print("El ángulo es agudo")
elif grados == 90:
    print("El ángulo es recto")
elif grados > 90 and grados < 180:
    print("El ángulo es obtuso")
else:
    grados == 180
    print("El ángulo es llano")