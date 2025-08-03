# Programa: Ejercicio1.py
# Propósito:
"""
    Define las variables x = 4, y = 5.6, z = 3, c = 4 + 5j, d = −3 + 2j, b = True, m = “Ejemplo de Python” y realiza lo siguiente:

    a. Calcula x + z,
    b. xz, yz, resto de la división x/z, (z − x)y2, cd, c/d.
    c. Comprueba el tipo de dato de cada variable.
    d. Calcula y + x/z y la división entera de y/x
    e. Comprueba que numero es mayor (x o z).
    f. Calculo el máximo y mínimo de x, y e z.
    g. Calcula el factorial de x
"""
# Autor: Adrián Losada Álvarez
# Fecha: 17/09/2021

#Importamos el módulo math.
from math import *

#Definimos las variables.
x = 4
y = 5.6
z = 3
c = 4 + 5j
d = -3 + 2j
b = True
m = "Ejemplo de Python"


#Apartado a.
print("a)")

a = x + z #Realizamos la operación.

#Mostramos el resultado.
print("x + z =",a)


#Apartado b.
print("b)")

#Realizamos las operaciones.
b1 = x * z
b2 = y * z
b3 = x % z
b4 = (z - x) * y * 2
b5 = c * d
b6 = c / d

#Mostramos los resultados.
print("x * z =",b1,"\ny * z =",b2,"\nresto de la división x / z =",b3,"\n(z - x) * y * 2 ,=",b4,"\nc * d =",b5,"\nc / d =",b6)


#Apartado c.
print("c)")

#Comprobamos el tipo de dato dado a cada variable.
print("La variable x es de tipo:",type(x))
print("La variable y es de tipo:",type(y))
print("La variable z es de tipo:",type(z))
print("La variable c es de tipo:",type(c))
print("La variable d es de tipo:",type(d))
print("La variable b es de tipo:",type(b))
print("La variable m es de tipo:",type(m))


#Apartado d.
print("d)")

#Cálculos.
d1 = y + (x / z)
d2 = y // x

#Mostramos los resultados.
print("y + (x / z) =",d1,"\ndivisión entera de y / x =",d2)


#Apartado e.
print("e)")

#Utilizamos el comando if/else para indicar cual es mayor/menor.
if x > z:
    print("El número X es mayor que el Z.")
else:
    print("El número Z es mayor que el número X.")


#Apartado f.
print("f)")

#Calculamos el máximo.
max = gcd(x,y,z)

#Calculamos el mínimo.
min = lcm(x,y,z)

#Mostramos la respuesta.
print("El máximo de X, Y e Z es:",max,"y el mínimo es:",min)


#Apartado g.
print("g)")

#Mostramos la respuesta.
print("El factorial de X es:\n",factorial(x))

#FIN