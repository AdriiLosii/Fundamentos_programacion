#1.- Crear dos tuplas con los días laborables y los del fin de semana.

# creamos  una tupla usando paréntesis
laborables  = ("lunes", "martes", "miércoles", "jueves", "viernes")
# creamos una tupla con el método "tuple"
finDeSemana = tuple(["sábado", "domingo"])

#2.- Crear una tupla cono la concatenación de las dos anteriores
semana = laborables + finDeSemana  

#3.- Listar los elementos de ambas tuplas
print ("Laborables:",laborables)
print ("Fin de semana:",finDeSemana)
print("\nSemana",semana)

#4.- Recorrer y mostrar por pantalla todos los elementos de la última tupla, indicando en qué posición están.
i=0
for dia in semana: # se recorren con for
    print(i, "->", dia)
    i+=1
#5.- Mostrar cuál es el primer día de la semana (índice 0)
print("Primer día de la semana:",semana[0])

#6.- Mostrar los primeros 5 días de la semana usando vistas (slicing)
print("Días laborables:",semana[0:5])

#7.- Mostrar los dos últimos días de la semana con índices negativos
print("Fin de semana:",semana[-2], "y", semana[-1])  

#8.- Pedir al usuario un día de la semana y usar la última tupla para repetir la petición hasta que el texto  coincida con un día.
respuesta=""
while (not respuesta in semana):# operador "in" para ver si está en la tupla
  respuesta = input("escribe un día de la semana: ").strip().lower()

#9.- Indicar qué número de día de la semana (1º, 2º ... 7º) se ha leído.
print ("el " + respuesta + " es el " + str(1+semana.index(respuesta)) + 
       "º día de la semana") #función "index" para saber dónde está

#10.- Indicar cuántos días tiene la tupla de días de la semana, usando Len.
print ("La semana tiene", len(semana), "días")
