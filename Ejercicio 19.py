"""19. Conversión de horas a turnos
Pide la hora (0-23) y determina si es "Mañana" (6-11), "Tarde" (12-17), "Noche"
(18-23) o "Madrugada" (0-5)."""

hora = int(input("Ingrese la hora (0-23): "))

if hora >= 0 and hora <= 5:
    print("Madrugada\n")
elif hora >= 6 and hora <= 11:
    print("Mañana\n")
elif hora >= 12 and hora <= 17:
    print("Tarde\n")
elif hora >= 18 and hora <= 23:
    print("Noche\n")
else:
    print("Hora inválida. Debe estar entre 0 y 23.\n")