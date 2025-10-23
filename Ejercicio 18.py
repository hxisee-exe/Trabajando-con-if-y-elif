"""18. Evaluación de temperatura
Solicita la temperatura en grados Celsius e imprime un mensaje dependiendo del
valor:
○ Menos de 0°C: “Hace mucho frío”
○ Entre 0°C y 20°C: “Clima fresco”
○ Entre 21°C y 30°C: “Clima agradable”
○ Más de 30°C: “Hace mucho calor.”"""


temperatura = float(input("Ingrese la temperatura en °C: "))

if temperatura < 0:
    print("Hace mucho frío\n")
elif temperatura >= 0 and temperatura < 20:
    print("Clima fresco\n")
elif temperatura >= 21 and temperatura < 30:
    print("Clima agradable\n")
else:  
    temperatura >= 30
    print("Hace mucho calor\n")

