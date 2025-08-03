import pandas as pd
import numpy as np
datos = {'nombre':['María', 'Luis', 'Carmen', 'Antonio'],
'edad':[18, 22, 20, 21],
'grado':['Economía', 'Medicina', 'Arquitectura', 'Economía'],
'correo':['maria@gmail.com', 'luis@yahoo.es', 'carmen@gmail.com', 'antonio@gmail.com']
}
df1 = pd.DataFrame(datos)
print('\nA partir de un diccionario cuyas claves son los nombres de las columnas y los valores son listas con los datos de las columnas')
print(df1)

print('\nA partir de una lista de listas con los datos de las columnas')
df2 = pd.DataFrame([['María', 18], ['Luis', 22], ['Carmen', 20]], columns=['Nombre', 'Edad'])
print(df2)

print('\nA partir de una lista de listas con los datos de las columnas')
df3 = pd.DataFrame([{'Nombre':'María', 'Edad':18}, {'Nombre':'Luis', 'Edad':22}, {'Nombre':'Carmen'}])
print(df3)

print('\nA partir de un array de NumPy')
df4 = pd.DataFrame(np.random.randn(4, 3), columns=['a', 'b', 'c'])
print(df4)