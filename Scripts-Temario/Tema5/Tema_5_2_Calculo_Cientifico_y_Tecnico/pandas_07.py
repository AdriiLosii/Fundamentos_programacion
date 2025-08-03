import pandas as pd
# Importación del fichero datos_colesteroles.csv
df = pd.read_csv('datos_colesteroles.csv', sep=';', decimal=',')
print(df.head(7))