from pylab import *      # importar todas las funciones de pylab
def f1(x):
    y = sin(x)
    return y

def f2(x):
    y = sin(x)+sin(5.0*x)
    return y
    
def f3(x):
    y = sin(x)*exp(-x/10.)
    return y

# array de valores que quiero representar
x = linspace(0, 10*pi, 800)

p1, p2, p3 = plot(x, f1(x), x, f2(x), x, f3(x))

# Añado leyenda, tamaño de letra 10, en esquina superior derecha
legend(('Funcion 1', 'Funcion 2', 'Funcion 3'),
prop = {'size':10}, loc = 'upper right')

xlabel('Tiempo / s')
ylabel('Amplitud / cm')
title('Representacion de tres funciones')

show()