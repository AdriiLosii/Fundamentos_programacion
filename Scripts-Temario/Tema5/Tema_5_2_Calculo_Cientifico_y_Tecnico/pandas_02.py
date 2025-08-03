import pandas as pd
s = pd.Series([1, 1, 1, 1, 2, 2, 2, 3, 3, 4])
print('Numero de elementos: ',s.count())
print('Suma de elementos: ',s.sum())
print('Serie con suma acumulada de elementos:\n',s.cumsum())
print('Serie con frecuencia de elementos:\n',s.value_counts())
print('Serie con frecuencia normalizada de elementos:\n',s.value_counts(normalize=True))
print('Serie con resumen descritivo\n',s.describe())