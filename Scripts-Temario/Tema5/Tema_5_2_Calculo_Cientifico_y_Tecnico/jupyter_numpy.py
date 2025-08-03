# %%
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
arr = np.array([1, 2, 3, 4, 5])
print(arr)
# %%
array = np.array([1, 2, 3, 4, 5])
array


# %% [markdown]
# # Esto es un título
# ## Esto es un subtítulo
# Esto es un parágrafo con __negritas__ y _cursivas_.

# %%
Tabla = pd.DataFrame(
    np.random.randint(
        0, 100, size=(4, 3)
    ),
    columns=['Pepe', 'María', 'Juan']
)
print(Tabla)


# %%
tabla = pd.DataFrame(
    np.random.randint(
        0, 100, size=(4, 3)
    ),
    columns=['Pepe', 'María', 'Juan']
)
tabla.plot()
plt.show()


# %%
np.zeros(3)

np.zeros([3, 3])

np.ones([3,3])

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
#Si no tienen la misma forma no podemos sumarlos:
arr_3 = np.array([9,10])
#arr_2 + arr_3

# %%
arr_2 - arr_1

# %% [markdown]
# # ¿Qué ocurriría si restamos un array a si mismo?
# ### Pues que obtenemos un array con todos los valores a cero.
arr_1 - arr_1

# %%
arr_1 * arr_2

#%%
arr_1 * 2

#%%
arr_4 = np.array(2)
arr_1 * arr_4

#%%
arr_1 / arr_2

#%%
arr_1 / 2

# %%
1 / arr_1
# %%
#arr_1 ** -1 

#%%
arr_1 ** -1.

# %%
arr_1 ** arr_2
# %%
arr_5 = np.array([[1,2],[3,4]])
arr_6 = np.array([[5,6],[7,8]])
arr_5 + arr_6


# %%
arr_7 = np.array([5,10])
arr_5 * arr_7

# %%
import numpy as np
arr = np.arange(0, 50, 5)
arr

# %%
arr[:3]
# %%
# Reiniciamos el array a como estaba
arr = np.arange(0, 50, 5)
# Extraemos una subarray
sub_arr = arr[0:4]
sub_arr

# %%
sub_arr[:] = 50
sub_arr

# %%
arr
# %%
arr = np.arange(0, 50, 5)
cop_arr = arr.copy()
cop_arr

# %%
cop_arr[:] = 50
cop_arr

# %%
arr
# %%
# %%
import numpy as np
# Primer nivel, 2 elementos en ancho
arr_1d = np.array(
    [1, 2]
)
arr_1d
#%%
# Segundo nivel, 2 elementos en ancho por 2 de alto,
# 4 elementos en total
arr_2d = np.array([
    [1, 2], 
    [3, 4]
])
arr_2d
#%%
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
#%%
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
