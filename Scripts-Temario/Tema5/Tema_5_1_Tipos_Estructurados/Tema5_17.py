import math # Para poder usar la funcion sqrt

def raices_cuadradas(lista):
    """
    Dada una lista como parámetro, que contiene una serie de
    números, la función retorna otra lista que contiene las
    raíces cuadradas de esos números
    """

    lista_resultado = [] # De momento esta vacia
    for dato in lista:
        lista_resultado.append(math.sqrt(dato))
    # Al salir del bucle tenemos la lista_resultado rellena
    return lista_resultado



# Para probar el ejemplo anterior, crearé una lista
p = [4, 25, 16, 9]
resultado = raices_cuadradas(p)
print ("La lista es:", p)
print ("Las raíces cuadradas son:", resultado)