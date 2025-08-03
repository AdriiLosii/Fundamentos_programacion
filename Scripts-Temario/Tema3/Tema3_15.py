print("Programa para la resolución de una ecuación de segundo grado ax2+bx+c=0")
from math import sqrt

#pedimos los valores. 
#Modificar la petición comprobando tipos para que no rompa el programa.
a=float(input('Dame el valor de a '))
b=float(input('Dame el valor de b '))
c=float(input('Dame el valor de c '))

#Calculamos las raíces de la ecuación de segundo grado
try:
    x1=-b+sqrt(b**2-4*a*c)/(2*a)
    x2=-b-sqrt(b**2-4*a*c)/(2*a)
    if x1==x2:
        print('Solución: x={0:.3f}'.format(x1))
    else:
        print("Las soluciones son X1=%.3f y X2=%.3f"%(x1,x2))
except ZeroDivisionError:
    if b!=0:
        print('La solucion es unica y es {0}'.format(-c/b))
    else:
        print('La ecuación tiene infinitas soluciones')
except ValueError:
    print("Las soluciones no son reales, porque el radicando es negativo")
