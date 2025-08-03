#1.- Crear un equipo de trabajo a partir de valores concretos y mostrar cuántos contiene.
equipo1={"Laura","Pedro","María","Fran"}
print (len(equipo1), "empleados en el primer equipo")

#2.- Comprobar si un elemento pertenece a un conjunto.
if ("Laura" in equipo1): 
	print("Laura está en el equipo")
else: 
	print("Laura no está en el equipo")

#3.- Añadir un empleado más al equipo anterior.
equipo1.add("Antón")

#4.- Eliminar un empleado del equipo anterior.
equipo1.discard("Fran")
print ("equipo 1:",equipo1)

#5.- Crear un segundo equipo (conjunto) a partir de una lista.
equipo2=set(["Sandra","Pedro","Lucas","María", "Ana"])
print ("equipo 2:",equipo2)

#6.- Usando el operador de unión crear un conjunto con los 2 anteriores.
empleados = equipo1 | equipo2
print ("total:",empleados)

#7.- Crear un conjunto con los empleados comunes a los 2 equipos iniciales.
comunes = equipo1 & equipo2
print ("comunes:",comunes)

#  8.- Comprobar que el equipo de empleados comunes está incluido en el segundo equipo creado.
if (equipo2 >= comunes): 
  print (comunes, "incluidos en el equipo 1")
else:
  print (comunes, "no incluidos en el equipo 1")

#  9.- Crear un conjunto con los elementos del primer equipo que no están en el segundo.
diferencia = equipo1 - equipo2
print("Trabajadores equipo 1 en exclusiva", diferencia)
