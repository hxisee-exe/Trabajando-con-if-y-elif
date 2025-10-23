""" 1. Número positivo, negativo o cero
Escribe un programa que solicite un número al usuario y determine si es positivo,
negativo o cero."""


numero = int(input("Escribe un número: "))

if numero > 0:
    print("El número es positivo")
    
elif numero < 0:
    print("El número es negativo")
    
else:
    print("El número es cero")
