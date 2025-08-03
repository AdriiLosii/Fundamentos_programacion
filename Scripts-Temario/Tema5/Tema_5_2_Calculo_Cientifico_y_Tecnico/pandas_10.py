import pandas as pd
from math import log
# Importación del fichero datos_colesteroles.csv
df = pd.read_csv('datos_colesteroles.csv', sep=';', decimal=',')
df['diabetes'] = pd.Series([False, False, True, False, True])
print(df)

print('aplicando logaritmos a la altura')
print(df['altura'].apply(log))

print('Resumen descriptivo del dataframe')
print(df.describe())

print('Eliminando la columna edad')
edad = df.pop('edad')
print(df)

print('Añadiendo una fila mas')
df = df.append(pd.Series(['Carlos Rivas', 28, 'H', 89.0, 1.78, 245.0], index=['nombre','edad','sexo','peso','altura','colesterol']), ignore_index=True)
print(df.tail())

print('Filtrado de filas segun condicion')
print(df[(df['sexo']=='H') & (df['colesterol'] > 260)])

print('Ordenando por columna ')
print(df.sort_values('colesterol'))

print('Dividiendo en grupos ')
print(df.groupby('sexo').groups)

print(df.groupby(['sexo','edad']).groups)
