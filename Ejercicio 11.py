"""11. Cálculo de impuestos
Pide al usuario su salario mensual y aplica los siguientes impuestos:
○ Menos de 10,000: 0%
○ Entre 10,000 y 30,000: 10%
○ Más de 30,000: 20%"""

salario = float(input("Ingrese su salario: "))

if salario < 10000:
    impuesto = 0
    print(f"Impuesto: {impuesto}%")
    salario_neto = salario
elif salario >= 10000 and salario < 30000:
    impuesto = 10
    print(f"Impuesto: {impuesto}%")
    salario_neto = salario * 0.90
else:  # salario >= 30000
    impuesto = 20
    print(f"Impuesto: {impuesto}%")
    salario_neto = salario * 0.80

print(f"Salario neto: ${salario_neto:.2f}\n")