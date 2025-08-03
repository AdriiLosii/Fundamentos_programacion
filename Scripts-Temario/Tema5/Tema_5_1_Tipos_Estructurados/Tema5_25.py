def cambiar_vocales(texto):
# Recorremos todos los índices para acceder a cada letra
    for i in range(len(texto)):
# Miramos si es una vocal
        if texto[i] in "aeiouAEIOU":
# Si lo es, la cambiamos. Esto es lo que dara error
            texto[i] =' '

# Para probar la función anterior creo un mensaje
mensaje = "Mensaje de prueba"
# Intento "borrar" sus vocales
cambiar_vocales(mensaje)
# Imprimo el resultado (en realidad esto nunca llegará a ejecutarse
# porque el programa "rompe" antes con un error)
print (mensaje)
