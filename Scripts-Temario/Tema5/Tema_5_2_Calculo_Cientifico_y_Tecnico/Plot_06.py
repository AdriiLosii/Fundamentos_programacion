# Importo el módulo de numeros aleatorios de numpy
from random import *
import matplotlib.pyplot as plt
# utilizo la función randn() del modulo random para generar
#Datos aleatorios para el ejemplo
mos = [int(random()*100) for _ in range(3000)]

# Genero el histograma
plt.hist(mos, bins=60, alpha=1, edgecolor = 'black',  linewidth=1)
#Si quiero usar 60 divisiones…
plt.show()