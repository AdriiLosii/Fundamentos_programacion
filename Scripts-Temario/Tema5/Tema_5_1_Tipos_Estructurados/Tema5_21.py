def intenta_modificar(x):
    print ("  Entramos dentro")
    print ("  x vale", x)
    x = [0, 0, 0]
    # Hemos cambiado el valor de x?
    print ("  Ahora x vale", x)

# Vamos a crear una variable a 
a = [1, 2, 3]
print ("a vale", a)

# Llamamos a la función intenta_modificar, pasándole a
intenta_modificar(a)
print ("Salimos de intenta_modificar")

# Habra cambiado el valor de a?
print ("Ahora a vale", a)
