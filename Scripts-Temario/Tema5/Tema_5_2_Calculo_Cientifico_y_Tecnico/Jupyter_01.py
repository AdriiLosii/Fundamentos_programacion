#%%
import numpy as np
x = np.array([2.0,4.6,9.3,1.2]) #Creación de un array directamente
print(x)
notas = [9.8,7.8,9.9,8.4,6.7] #Crear una lista
notas = np.array(notas)    #y convertir la lista a array
notas

# %%
numeros = np.arange(10.)  # Array de numeros(floats) de 0 a 9
print('\nnumeros',numeros)
lista_ceros = np.zeros(10)    # Array de 10 ceros (floats)
print('\n todo ceros',lista_ceros)
lista_unos = np.ones(10)    # Array de 10 unos (floats)
print('\n todo unos',lista_unos)
otra_lista = np.linspace(0,30,16)  # Array de 16 números, de 0 a 30 ambos incluidos
print('\n lista equiespaciados',otra_lista)

# %%
print('\n',numeros[3:8])   #Elementos desde el tercero al séptimo
print('\n',numeros[:4])   #Elementos desde el primero al cuarto
print('\n',numeros[5:])   #Elementos desde el quinto al final
print('\n',numeros[-3])   #El antepenúltimo elemento (devuelve un elemento, no un array)
print('\n',numeros[:])    #Todo el array, equivalente a print(numeros)
print('\n',numeros[2:8:2])   #Elementos del segundo al séptimo, pero saltando de dos en dos

# %%
print(len(numeros))
print(numeros.shape)

# %%
enteros = np.arange(6)
print(enteros)
print(type(enteros))
print(type(enteros[0]))
decimales = enteros.astype('float')
print(type(decimales))
print(type(decimales[0]))
# En algunos ordenadores puede dar float32
print(decimales)
print(decimales.shape) # Forma o tamaño del array

# %%
x = np.array([5.6,7.3,7.7,2.3,4.2,9.2])
print(x+decimales)
print(x*decimales)
print(x/decimales)

# %%
a=np.array([1,2,3], dtype="float")
print('el array a',a)
print('el array a dividido por 2',a/2)
print('el array a multiplicado por 2',a*2)
print('el array a menos por 2',a-2)
b=np.array([3,1,0], dtype="float")
print('el array b',b)
print("producto de dos vectores ",a*b)


# %%
print('el array a',a)
print('los mayores que 2',a>2)
print('los mayores o iguales que 2',a>=2)
b=np.array([1,4,5], dtype="int")       
print('el array b',b)
print("igualdad elemento a elemento2 en a",a==a)
print("desigualdad elemento a elemento2 de a y b",a!=b)


# %%
a=np.arange(4) 
print('el array a',a)
ab=a>1
print('los mayores que 1',ab)
b = np.ones(4 , dtype = bool)       
print('el array b',b)
print('a and b',ab&b)
print('not ab',~ab)
print('a or b', ab|b)


# %%
z = np.concatenate((x,decimales))
print(z)
z = np.concatenate((x,[7]))
print('\n',z)


# %%
y=np.insert(z,[2,4,-1],[10,20,30])
print(y)
# Añadimos 100 al final delarray z
z = np.append(z, 100)
print(z)
# Añadimos 200 al array z, en el tercer puesto (índice 2)
z = np.insert(z, 2, 200)
print(z)

#%%
y=np.insert(z,[2,4,-1],[10,20,30])
print(y)


# %%
A = np.array([True, False, True])
B = np.array([False, False, True])
print(A*B)
C = np.array([1, 2, 3])
print(A*C)
print(B*C)


# %%
# Array con enteros de 0 a 9
mi_array = np.arange(0,100,10)
print(mi_array)
# Array de indices numéricos con números de 0-9 de 2 en 2
indices1 = np.arange(0,10,2)
print(mi_array[indices1])
# Array de indices booleanos
indices2 = np.array([False, True, True, False, False, True, False, False, True, True])
print(mi_array[indices2])

# %%
# Creamos un array usando un operador booleano
mayores50 = mi_array > 50
print(mayores50)
# Lo utilizamos como índices para seleccionar los que cumplen esa condición
print(mi_array[mayores50])

# %%
a=np.array(['1','2','3'])  
print(a)
b=np.array(a, dtype="int")
print(b)
c=np.array(a, dtype="float32")       
print(c)
print(b.dtype)
d=np.float32(a) 
print(d)
f=a.astype('int8')
print(f)
f

# %%
a=np.array([2,-3,4,1,0],dtype='int')
print(a)
b=np.sort(a)
print(b)
indices=np.argsort(a)
print(indices)
print(a[indices])
b[::-1]

# %%
# Array de 3 filas y 3 columnas
arr0 = np.array([[10,20,30],[9, 99, 999],[0, 2, 3]])
print(arr0)
#%%
# Array de 0 con 2 filas y 3 columnas
arr1 = np.zeros((2,3))
print(arr1)
#%%
# Array de 1 con 4 filas y 1 columna
arr2 = np.ones((4,1))
print(arr2)
#%%
# Array unidimensional de 9 elementos y cambio su forma a 3x3
arr3 = np.arange(9).reshape((3,3))
print(arr3)
#%%
print(arr2.shape)
#%%
# Primer elemento de la primera fila y primera columna (0,0)
print(arr0[0,0])
#%%
# Primera columna
print(arr0[:,0])
#%%
# Primera fila
print(arr0[0,:])
#%%
# Elementos 0 y 1 de la primera fila
print(arr0[0,:2])

# %%
# Asigno el primer elemento a 88
arr0[0,0] = 88
# Asigno elementos 0 y 1 de la segunda fila
arr0[1,:2] = [50,60]
# Multiplico por 10 la última fila
arr0[-1,:] = arr0[-1,:]*10
print(arr0)
#%%
a=np.arange(12).reshape([3,4])   
print(a)
#%%
condicion=np.mod(a,3)==0
print(condicion)  
#%%
np.extract(condicion,a) #devuelve elementos del array donde la condición es cierta.

b=np.array([[2,3],[1,4],[3,7]])
print(b)

# %%
# compress es la generalización de extract. Devuelve un array ndimensional. compress([0,1],b,axis=0)
np.array([[1, 4]])
np.compress([False,True],b,axis=0)

np.compress([1,0,1],b,axis=0)

np.compress([0,1],b,axis=1)


c=np.arange(12).reshape([2,6])
print(c)

print(np.argmax(c)) #valor máximo 


d=np.arange(5)
print(d)

a=np.array([2,-3,4,1,0],dtype='int')
np.nonzero(a)#aquellos índices distintos de 0

#%%
e=d/0.0
print(e)

np.isnan(e) #si es Not a Number

np.isinf(e) #si es infinito

# %%
A = np.array([[1,2,3],[4,5,6], [7,8,9]])
A*A  # Aquí hace producto matricial, no elemento a elemento como con arrays
#%%
Am = np.mat(A)  # Convertimos a matriz
Am*Am

#%%
Am.T  #Matriz traspuesta

#%%
Am.diagonal()

#%%
import numpy.linalg as nplg
nplg.linalg.det(Am)   # Determinante
#%%
nplg.linalg.eigvals(Am)   # Autovalores
#%%
# Resolución de ecuaciones lineales.
a = np.array([[3,1],[1,2]])
b = np.array([9,8])
nplg.linalg.solve(a, b)

# %%
from numpy.random import *
# Número decimal entre 0 y 1
np.random.rand()
#%%
# Array 1D de decimales entre 0 y 1
np.random.rand(4)
#%%
# Array 2D de decimales entre 0 y 1
np.random.rand(4,2)
#%%
# Array 3D de decimales entre 0 y N
np.random.uniform(10, size=[2,2,2])
#%%
# Array 4D de decimales entre -N y M
np.random.uniform(-10, 10, size=[2,2,2,2])
#%%
# Número entero entre 0 y N
np.random.randint(10)
#%%
# Array de enteros entre 0 y N
np.random.randint(10, size=[3,2])
#%%
# Array de enteros entre -N y M
np.random.randint(-10, 10, size=[3,2])
# %%
# Array uniforme (con curva gaussiana)
np.random.normal(size=100)

#%%
arr = np.arange(10)
# Desordenar un array (lo cambia)
np.random.shuffle(arr)
print(arr)

# %%
a=np.array([[1,2,3],[2,-1,0],[1,0,2]])
nplg.det(a)
#%%
nplg.inv(a)
#%%
nplg.eig(a)

# %%

# %%
