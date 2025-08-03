from pylab import *
x = arange(0.5,5,0.05)
p = plot(x,log10(x)*sin(x**2))
xlabel('Eje X')        # Etiqueta del eje OX
ylabel('Eje Y')        # Etiqueta del eje OY
title('Mi grafica')    # Título del gráfico
text(1, -0.4, 'Nota')  # Texto en coodenadas (1, -0.4)
show()