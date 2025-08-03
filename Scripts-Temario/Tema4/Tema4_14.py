def pide_datos_persona():
    """Devuelve el nombre, apellidos y edad, tras pedirlos por teclado.
    
    :return: lo siguiente, en el mismo orden:
        nombre -- el nombre de la persona, como cadena
        apellidos -- los apellidos de la persona, como cadena
        edad -- la edad de la persona, como entero.
    """
    
    nombre = input("Dame tu nombre: ")
    apellidos = input("Dame tus apellidos: ")
    edad = int(input("Dame tu edad: "))
    return nombre, apellidos, edad

help(pide_datos_persona)
