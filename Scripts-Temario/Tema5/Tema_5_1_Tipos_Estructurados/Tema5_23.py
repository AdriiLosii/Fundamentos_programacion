import math # Para poder usar la funcion sqrt
def raices_cuadradas_in_situ(lista):
    """Dada una lista como parámetro, que contiene una serie de números, 
    la función MODIFICA esa lista cambiando cada elemento por su raíz cuadrada.
    """
    for i in range(len(lista)):
        lista[i] = math.sqrt(lista[i])
    #return lista

# No es necesario retornar ningun valor, ya están todos en la lista

# Para probar el ejemplo anterior, crearé una lista
p = [4, 25, 16, 9]
print ("Antes de llamar, la lista es:", p)
resultado = raices_cuadradas_in_situ(p)
print ("Después de llamar, la lista es:", p)
print ("El valor retornado por la función es", resultado)
