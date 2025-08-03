print("Programa para la resolución de una ecuación de segundo grado ax2+bx+c=0")
from math import sqrt

#pedimos los valores
a=float(input('Dame el valor de a '))
b=float(input('Dame el valor de b '))
c=float(input('Dame el valor de c '))

#calculamos las raíces de la ecuación de segundo grado
if a!=0:
    radicando = b**2-4*a*c
    if radicando>=0:
        x1=(-b+sqrt(b**2-4*a*c))/(2*a)
        x2=(-b-sqrt(b**2-4*a*c))/(2*a)
        print("Las soluciones son X1=%.3f y X2=%.3f" %(x1,x2))
    else: #radicando es <0
        print("Las soluciones no son reales, porque el radicando es negativo")
else:#a==0
    if b!=0:
        print('La solucion es unica y es %.3f'%(-c/b))
    else: #a==0 y b==0
        print(' No existe ecuacion, puesto que a==0, b==0 y por tanto c==0')
