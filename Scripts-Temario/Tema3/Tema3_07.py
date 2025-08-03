print("Programa para la resolución de una ecuación de primer grado ax2+bx+c=0")
from math import sqrt

#pedimos los valores
a=float(input('Dame el valor de a '))
b=float(input('Dame el valor de b '))
c=float(input('Dame el valor de c '))

#calculamos las raíces de la ecuación de segundo grado
x1=(-b+sqrt(b**2-4*a*c))/(2*a)
x2=(-b-sqrt(b**2-4*a*c))/(2*a)
    
print("Las soluciones son X1={0:.3f} y X2={1:.3f}".format(x1,x2))
