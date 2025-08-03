# Ejercicio 63
# Escribir una función que reciba como parámetros una lista de números y un número.
# La función devolverá el producto del número y del vector que está representado como lista de números.

import numpy as np


def genera_lista():
    x = int(input("Determina la longitud de la primera lista: "))
    return np.random.randint(0, 10, x)


def producto_por_escalar(lista, x):
    producto = lista*x
    return producto

"""

# similar a los anteriores, con una lista y un escalar como parametros.
def producto_por_escalar(v, a):

    resultado = [0] * len(v)
# en cada iteracion se almacena en la componente i esima del resultado el producto de la componente i esima por el escalar
    for i in range(len(resultado)):
        resultado[i] = v[i] * a
    return resultado

"""

# Pedimos los datos necesarios
lista = genera_lista()
print("la lista generada es", lista)
x = int(input("Determina el escalar por el que quieras multiplicar la lista: "))

print(producto_por_escalar(lista, x))
