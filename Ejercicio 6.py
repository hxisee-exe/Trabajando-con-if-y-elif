""" 6. Calificación aprobatoria
Solicita la calificación de un estudiante (0-100) y determina si aprobó (mínimo 60) o
reprobó."""

print("la calificación es de 0 a 100")

calificacion = int(input("Ingrese la calificación: "))
if calificacion:
     if calificacion >= 60:
        print("Aprobó")
     else:
        print("Reprobó")     
else:
    print("Error")
