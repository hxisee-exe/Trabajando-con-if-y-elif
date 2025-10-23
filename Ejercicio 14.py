"""14. Conversión de calificaciones
Solicita la calificación numérica de un estudiante (0-100) y conviértela en una letra:
○ 90-100: A
○ 80-89: B
○ 70-79: C
○ 60-69: D
○ 0-59: F"""

calificacion = float(input("Ingrese la calificación (0-100): "))

if calificacion >= 0 and calificacion <= 100:
    if calificacion >= 90 and calificacion <= 100:
        print("Calificación: A\n")
    elif calificacion >= 80 and calificacion <= 89:
        print("Calificación: B\n")
    elif calificacion >= 70 and calificacion <= 79:
        print("Calificación: C\n")
    elif calificacion >= 60 and calificacion <= 69:
        print("Calificación: D\n")
    elif calificacion >= 0 and calificacion <= 59:
        print("Calificación: F\n")