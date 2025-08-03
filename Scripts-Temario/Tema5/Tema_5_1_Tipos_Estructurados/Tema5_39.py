def zeros(filas,columnas):
# Lista vacía
    a = []
# Tantas veces como filas
    for i in range(filas):
# añadir una fila con tantas columnas como ancho
        a.append([0] * columnas)
# retornar la matriz
    return a
def pide_matriz_float(filas,columnas):
#Pide una matriz de reales por el teclado
# se crea la matriz
    a = zeros(filas, columnas)
# se recorre, en cada iteración se pide uno de los elementos
    for i in range(filas):
        for j in range(columnas):
# se muestran los índices de los elementos que se piden
            print("Dame el elemento A[", i, "][", j, "]=", end=' ')
            a[i][j] = float(input())
    return a
def muestraMatriz(a):
#se recorre la lista de listas usando indices y dos for anidados
    for i in range(len(a)):
        for j in range(len(a[i])):
#después de cada valor espacio en blanco en lugar de ’\n’
            print (a[i][j],end=' ')
#siguiente linea
        print()
    print('\n',a)
#llamada de ejemplo
x = pide_matriz_float(2, 3)
muestraMatriz(x)
