from pylab import *      # importar todas las funciones de pylab
# array de valores que quiero representar
x = linspace(0, 10*pi, 800)
p1 = plot(sin(x))       # Crea una figura en una ventana (Figure 1)

figure(2)                # Crea una nueva figura vacía en otra ventana (Figure 2)
p2 = plot(cos(x))       # Dibuja el gráfico en la figura 2
title('Funcion coseno')  # Añade un título a la figura 2

figure(1)                # Activo la figura 1
title('Funcion seno')    # Añade un título a la figura 2
show()