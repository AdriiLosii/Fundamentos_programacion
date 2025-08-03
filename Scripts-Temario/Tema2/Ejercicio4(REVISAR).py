# Programa: Ejercicio4.py
# Propósito: Calcula el valor más próximo, valor por exceso, valor por defecto y parte entera.
# Autor: Adrián Losada Álvarez
# Fecha: 17/09/2021

#Importamos cmath para trabajar con números complejos.
from cmath import *

#Asociamos valor a las variables.
x = 4.2
y = -3.7
z = (-3.6 + 4.2j)

#Mostramos el valor más próximo de las distintas variables.
print("Valor más próximo:")
print("X:",round(4.2))
print("Y:",round(-3.7))
print("Z:",round(-3.6),"+",round(4.2),"j.")

#Mostramos el valor por exceso de las distintas variables.
print("Valor por exceso:")
print("X:",round(x - int(x),1))
print("Y:",round(y - int(y),1))
print("Z:",round(-3.6 - 3,1),"+",round(4.2 - 4,1),"j.")

#Mostramos el valor por defecto de las distintas variables.
print("Valor por defecto:")
print("X:",x)
print("Y:",y)
print("Z:",z)

#Mostramos la parte entera de las distintas variables.
print("Parte entera:")
print("X:",int(x))
print("Y:",int(y))
print("Z:",int(-3.6),"+",int(4.2),"j.")

#FIN