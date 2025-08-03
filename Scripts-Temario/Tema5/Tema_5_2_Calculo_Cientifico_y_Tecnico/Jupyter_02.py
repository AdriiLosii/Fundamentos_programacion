# %%
import numpy as np
np.zeros(3)

# %%
np.zeros([3, 3])
# %%
np.ones([3, 3])
# %%
np.eye(3)
# %%
# Rango de 0 a 4
np.arange(4)
# Rango 0 a 4 decimal
np.arange(4.)
# Rango de -3 a 4
np.arange(-3, 3)
# Rango de 0 a 20 cada 5 números
np.arange(0, 20, 5)

# %%
# Dados dos arrays
arr_1 = np.array([1, 2, 3, 4])
arr_2 = np.array([5, 6, 7, 8])
# Los sumamos
arr_1 + arr_2

# %%
# Si no tienen la misma forma no podemos sumarlos:
arr_3 = np.array([9, 10])
arr_2 + arr_3

# %%
arr_2 - arr_1
# %% [markdown]
# # ¿Qué ocurriría si restamos un array a si mismo?
# ### Pues que obtenemos un array con todos los valores a cero.
arr_1 - arr_1

# %%
arr_1 * arr_2

# %%
arr_1 * 2
# %%
arr_1 / arr_2
# %%
print(arr_1)
1 / arr_1
# %%
arr_1 ** -1.
# %%
arr_1 ** arr_2
# %%
arr_5 = np.array([[1, 2], [3, 4]])
arr_6 = np.array([[5, 6], [7, 8]])
arr_5 + arr_6

# %%
arr = np.arange(0, 50, 5)
arr

# %%
arr = np.arange(0, 50, 5)
cop_arr = arr.copy()
cop_arr
# %%
arr_2d = np.array(([0, 5, 10], [15, 20, 25], [30, 35, 40]))
arr_2d

# %%
arr_2d = np.zeros((5, 10))
arr_2d
for row in arr_2d:
    print(row)
for i, row in enumerate(arr_2d):
    arr_2d[i] = i

arr_2d
# %%
# Primer nivel, 2 elementos en ancho
arr_1d = np.array(
    [1, 2]
)
arr_1d
# Segundo nivel, 2 elementos en ancho por 2 de alto,
# 4 elementos en total
arr_2d = np.array([
    [1, 2],
    [3, 4]
])
arr_2d
# Tercer nivel, 2 elementos en ancho por 2 de alto
# por 2 de profundidad, 8 elementos en total
arr_3d = np.array([
    [
        [1, 2],
        [3, 4]
    ],
    [
        [5, 6],
        [7, 8]
    ]
])
arr_3d
# Cuarto nivel, 2 elementos en ancho por 2 de alto
# por 2 de profundidad por 2 más, 16 en total
arr_4d = np.array([
    [
        [
            [1, 2],
            [3, 4]
        ],
        [
            [5, 6],
            [7, 8]
        ]
    ],
    [
        [
            [9, 10],
            [11, 12]
        ],
        [
            [13, 14],
            [15, 16]
        ]
    ]
])
arr_4d
# %%
# Array 3d de ceros 2x2x2
arr_3d = np.zeros([2, 2, 2])
arr_3d
# Array 4d de unos 2x2x2x2
arr_4d = np.ones([2, 2, 2, 2])
arr_4d
# %%
arr = np.array([[1, 2, 3], [4, 5, 6]])
arr
# Traspuesta
arr.T
# Traspuesta de la transpuesta
arr.T.T
# %%
# Declaramos un par de arrays de prueba
arr_1 = np.arange(1, 6)
arr_2 = np.array([-3, 7, 3, 13, 0])
# Suma
np.add(arr_1, arr_2)
# Resta
np.subtract(arr_2, arr_1)
# Raíz cuadrada
np.sqrt(arr_1)
# Potencia
np.power(arr_1, 2)
# Signo
np.sign(arr_1)

# %%
# Generamos un array con números aleatorios repetidos
arr = np.random.randint(0, 4, 10)
arr
# Aplicamos el filtro unique
np.unique(arr)

# %%
# Generamos un array de 2*3 con números aleatorios
arr = np.arange(1, 7).reshape(2, 3)
arr
# Sumatorio
arr.sum()
# Media
arr.mean()
# Desviación estándar
arr.std()
# Varianza
arr.var()

# %%
arr_1 = np.random.randint(0, 4, [3, 3])
arr_1
# Para guardarlo utilizamos la ruta y la extensión .npy
np.save('arr_1.npy', arr_1)

#%%
from numpy.linalg import *
a=array([[1,2,3],[2,-1,0],[1,0,2]])
det(a)

# %%
