def suma_de_los_cuadrados(lista):
#Dada una lista como parámetro, que contiene una serie de números, la función retorna la suma de los cuadrados
    suma_2 = 0
    for dato in lista:
        suma_2 = suma_2 + dato**2
# Al salir del bucle tenemos el resultado, que retornamos
    return suma_2


# Para probar el ejemplo anterior, crearé una lista
p = [1, 2, 3, 4]
resultado = suma_de_los_cuadrados(p)
print ("La lista es:", p)
print ("La suma de los cuadrados es", resultado)