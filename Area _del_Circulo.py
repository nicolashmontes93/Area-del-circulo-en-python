import math

 #1-Solicitar al usuario que ingrese el radio

radio = float (input("Por favor ingrese el radio del circulo, "))

#2-Calcular el area del circulo utilizando la formula area = π * radio ^ 2

area = math.pi * (radio**2)

#3-Mostrar al usuario el resultado.

print ("El area del circulo con radio", radio , "es", area )