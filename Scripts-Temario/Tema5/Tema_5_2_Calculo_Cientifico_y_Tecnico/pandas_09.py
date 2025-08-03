import pandas as pd
# Importación del fichero datos_colesteroles.csv
df = pd.read_csv('datos_colesteroles.csv', sep=';', decimal=',')
print('\n Valor posicion [1,3] del dataframe:',df.iloc[1, 3])
print('\n Dataframe correspondiente fila 1 y dos columnas\n',df.iloc[1, :2])

print('\n Valor posicion [1,colesterol] del dataframe: ',df.loc[2, 'colesterol'])
print('\n Dataframe correspondiente a las tres primeras filas y a la columnas colesterol y peso \n',df.loc[:3, ('colesterol','peso')])
print('\n Serie con los elementos de la columna de nombre colesterol \n',df['colesterol'])
