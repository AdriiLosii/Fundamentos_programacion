# leer dos variables a la vez 
x, y = input("Dame dos valores separados por espacio  ").split() 
print("Número de chicos: ", x) 
print("Número de chicas: ", y) 
print() 

# múltiples entradas a la vez
X = [int(x) for x in input("Introduce multiples valores separados por \',\':").split(',')] 
print("Números de la lista son: ", X)

correo = "info@gmail.com"
separado = correo.split('@')
print("El usuario es {0} y el dominio {1}".format(separado[0], separado[1]))
# El usuario es info y el dominio gmail.com

#Trocea en palabras un texto dado 
t = input("Dame una frase: ")
print(str.split(t))

# Datos cualitativos de un texto 
t = input("Dame una frase: ")
print("Palabras:", len(str.split(t)), ", caracteres:", len(t), ".")

# Trocea en valores usando la coma
t = input("Dame valores separados por comas: ")
for x in str.split(t,','):
	print(x, end=' ')
print()
