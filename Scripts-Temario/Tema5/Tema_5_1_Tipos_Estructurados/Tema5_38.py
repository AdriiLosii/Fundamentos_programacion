#Pedimos la dimension de la matri
m=int(input('Dime el numero de filas: '))
n=int(input('Dime el numero de columnas: '))

#Creamos la matriz
M=[]
for i in range (m):
    M.append([0]*n)

#Y leemos su contenido por teclado
for i in range (m):
    for j in range (n):
        M[i][j]=float(input('Dame la componente ({0},{1}): '.format(i,j)))
        
print(M)