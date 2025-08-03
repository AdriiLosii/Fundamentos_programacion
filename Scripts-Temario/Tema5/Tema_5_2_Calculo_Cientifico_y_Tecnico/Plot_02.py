from pylab import *      # importar todas las funciones de pylab
x = arange(10.)          # array de floats, de 0.0 a 9.0
x2=x**2
x3=x**3
# Hago tres dibujos, capturando sus instancias
# en las variables p1, p2 y p3
p1, p2, p3 = plot(x, x,'b.',x, x2, 'rd', x, x3, 'g^')

p1.set_marker('o')     # Cambio el símbolo de la gráfica 1
p3.set_color('y')      # Cambio el color de la gráfica 3
draw()                 # Hacer los cambios
show()                 # Muestro en dibujo por pantalla
