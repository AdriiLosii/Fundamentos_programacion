import numpy as np
from scipy import interpolate
import matplotlib.pyplot as plt
 
#array
x = np.linspace(0,3,10)
# generamos datos experimentales de ejemplo)
y = np.exp(-x/3.0)
# Interpol
interpolacion = interpolate.interp1d(x, y)
# array con mas puntos en el mismo intervalo
x2 = np.linspace(0,3,1000)
# Evaluamos x2 en la interpolacion
y2 = interpolacion(x2)
plt.figure
plt.plot(x, y, 'ok')
plt.plot(x2, y2, '-c')
plt.legend(('Datos conocidos', 'Datos experimentales interpolados'))
plt.show()
