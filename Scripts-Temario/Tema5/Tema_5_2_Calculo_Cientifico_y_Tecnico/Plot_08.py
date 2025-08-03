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

# Figura con una fila y tres columnas, activo primer subgráfico
subplot(131)
p1 = plot(x,f1(x),'r-')
# Etiqueta del eje Y, que es común para todas
ylabel('Amplitud / cm')
title('Funcion 1')

# Figura con una fila y tres columnas, activo segundo subgráfico
subplot(132)
p2 = plot(x,f2(x),'b-')
# Etiqueta del eje X, que es común para todas
xlabel('Tiempo / s')
title('Funcion 2')

# Figura con una fila y tres columnas, activo tercer subgráfico
subplot(133)
p3 = plot(x, f3(x),'g-')
title('Funcion 3')
show()