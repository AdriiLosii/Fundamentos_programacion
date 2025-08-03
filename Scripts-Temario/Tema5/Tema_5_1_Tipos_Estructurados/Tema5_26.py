def cambiar_vocales(texto):

    resultado = ""
    # Recorremos todos los índices para acceder a cada letra
    for letra in texto:
    # Miramos si es una vocal
        if letra in "aeiouAEIOU":
    # Si lo es, concatenamos "_" al resultado
            resultado = resultado + "_"
        else:
    # Si no, concatenamos la letra en cuestión
            resultado = resultado + letra
    # Una vez salimos del bucle, tenemos la cadena formada
    # No olvidarse de retornarla!
    return resultado

# Para probar la función anterior creo un mensaje
mensaje = "Mensaje de prueba"
# Borramos sus vocales, pero debo recoger el resultado en otra variable
cambiado = cambiar_vocales(mensaje)
# Imprimir cadena original y cambiada:
print(mensaje)
print(cambiado)