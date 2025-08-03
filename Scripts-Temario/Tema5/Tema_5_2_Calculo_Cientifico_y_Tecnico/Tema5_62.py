# Ejercicio 62
# Escribir una función que reciba como parámetros dos listas, representando dos vectores numéricos.
# La función devuelve el producto escalar de ambos vectores.

import numpy as np


def escalar(a, b):
    return np.dot(a, b)


def producto_vectores(lista1, lista2):
    return sum(lista1*lista2)


def genera_lista():
    x = int(input("Determina la longitud de la primera lista: "))
    return np.random.randint(0, 10, x)

"""
# En este caso no se puede iterar sobre las listas (con lo que se ha visto en teoría) porque es necesario recorrer en paralelo las dos, que representan dos vectores.

def producto_escalar(v1, v2):
    # como se va a hacer un sumatorio se inicializa resultado a 0
    resultado = 0  # se supone que v1 y v2 tienen la misma longitud
    for i in range(len(v1)):
        # se acumula en resultado el producto de las componentes que ocupan la misma posición
        resultado = resultado + v1[i] * v2[i]
    return resultado

"""


# Pedimos los datos necesarios
lista1 = genera_lista()
print("la lista generada es", lista1)

lista2 = genera_lista()
print("la lista generada es", lista2)

if len(lista1) == len(lista2):
    print("El producto escalar es", escalar(lista1, lista2))
    print('Con el otro método...', producto_vectores(lista1, lista2))
else:
    print("ERROR: NO TIENEN EL MISMO NÚMERO DE COMPONENTES")
