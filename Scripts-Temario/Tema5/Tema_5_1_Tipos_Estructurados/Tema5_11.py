# Para calcular raíces cuadradas necesitamos la función sqrt del modulo math
import math
# Inicializamos la lista p con una serie de números
p = [4, 9, 27, 100, 110]

# Calculemos la suma de los cuadrados
suma_2 = 0 # de momento vale cero
for dato in p:
    suma_2 = suma_2 + dato**2
    
print ("Lista p =", p)
print ("La suma de los cuadrados vale", suma_2)

# Creemos ahora una nueva lista que contenga las raíces cuadradas de cada
# uno de los datos de la lista p


# La nueva lista con los resultados, inicialmente vacía:
raices_cuadradas = []
# Rellenemos la lista anterior, mediante un bucle
for dato in p:
    raices_cuadradas.append(math.sqrt(dato))
print ("Raices cuadradas:", raices_cuadradas)