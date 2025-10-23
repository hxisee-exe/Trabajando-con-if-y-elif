"""20. Clasificación de IMC
Solicita el peso (kg) y la altura (m) de una persona, calcula su Índice de Masa
Corporal (IMC = peso / altura²) y clasifícalo:
○ <18.5: Bajo peso
○ 18.5-24.9: Normal
○ 25-29.9: Sobrepeso
○ 30 o más: Obesidad"""

peso = float(input("Ingrese su peso en kilogramos: "))
altura = float(input("Ingrese su altura en metros: "))

imc = peso / (altura ** 2)
print(f"Su IMC es: {imc:.2f}")

if imc < 18.5:
    print("Clasificación: Bajo peso\n")
elif imc > 18.5 and imc <= 24.9:
    print("Clasificación: Normal\n")
elif imc > 25 and imc <= 29.9:
    print("Clasificación: Sobrepeso\n")
else:  
    print("Clasificación: Obesidad\n")