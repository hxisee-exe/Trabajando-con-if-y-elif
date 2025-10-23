"""5. Descuento por edad
Un cine ofrece un descuento del 50% a personas mayores de 60 años. Solicita la
edad del usuario y determina si aplica para el descuento."""

edad = int(input("Ingrese la edad: "))

if edad >= 60:
    print("El usuario es mayor de 60 años, aplica el descuento")
    
else:
    print("El usuario no es mayor de 60 años, no aplica el descuento")