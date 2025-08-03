# Eliminar los elementos repetidos de una secuencia

t = input("Dame unos cuantos valores separados por comas: ")
l = str.split(t, ',')

s = sorted(set(l))
print("los elementos sin repeticiones son: ", end='')
print(s)
for x in s:
    print(x, end=' ')
print()
