# Para calcular raíces cuadradas necesitamos la función sqrt del modulo math
import math
# Inicializamos la lista p con una serie de números
p = [4, 9, 27, 100, 110]

# Calculemos la suma de los cuadrados
suma_2 = 0 # de momento vale cero
for i in range(len(p)):
    suma_2 = suma_2 + p[i]**2

print ("Lista p =", p)
print ("La suma de los cuadrados vale", suma_2)


# Creemos ahora una nueva lista que contenga las raíces cuadradas de cada
# uno de los datos de la lista p
# La nueva lista con los resultados, inicialmente vacía:
raices_cuadradas = []


# Rellenemos la lista anterior, mediante un bucle
for i in range(len(p)):
    raices_cuadradas.append(math.sqrt(p[i]))
print ("Raices cuadradas:", raices_cuadradas)