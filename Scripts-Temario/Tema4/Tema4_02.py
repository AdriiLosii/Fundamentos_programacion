#Tema4_02. Solucion 1
def es_mayor_de_edad(edad):
    if edad<18:
        resultado = False
    else:
        resultado = True
    return resultado
"""
#Solucion 2
def es_mayor_de_edad(edad):
    if edad<18:
        return False
    else:
        return True

#Solucion 3
def es_mayor_de_edad(edad):
    return edad>=18
"""

a=int(input("dame la edad "))
print(es_mayor_de_edad(a))
