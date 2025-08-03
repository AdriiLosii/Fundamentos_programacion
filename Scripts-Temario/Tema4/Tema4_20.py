mi_variable_global = 20

def una_funcion():
    global mi_variable_global #En este caso sí vamos a modificar a la global
    mi_variable_global = 10 #Ahora la variable es 10, no 20
    print("Una función, la variable global es: " + str(mi_variable_global))

def otra_funcion():
    print("Otra función, la variable global es: " + str(mi_variable_global))

una_funcion()
otra_funcion()
