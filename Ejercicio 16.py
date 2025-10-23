"""16. Calculadora de descuentos
Solicita el precio de un producto y aplica descuentos según el monto:
○ Menos de $50: sin descuento
○ Entre $50 y $100: 5%
○ Más de $100: 10%"""

precio = float(input("Ingrese el precio del producto: $"))

if precio < 50:
    descuento = 0
    precio_final = precio
    print(f"Descuento: {descuento}%")
elif precio >= 50 and precio < 100:
    descuento = 5
    precio_final = precio * 0.95
    print(f"Descuento: {descuento}%")
else:  
    descuento = 10
    precio_final = precio * 0.90
    print(f"Descuento: {descuento}%")

print(f"Precio final: ${precio_final:.2f}\n")