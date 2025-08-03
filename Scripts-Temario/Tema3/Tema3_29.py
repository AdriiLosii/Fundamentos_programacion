# Tema3_21. Importamos sqrt de math
from math import sqrt
#inicializamos la variable a leer

x=-1
while x<0:
#pedimos un valor positivo de x
    x= float(input("Introduce un numero positivo: "))
#que pasa si el usuario introduce un número negativo?
#que no sale del bucle while hasta que le de un numero positivo de x

print ("La raíz de {0} es {1}".format(x,sqrt(x)))


