def pide_datos_persona():
    """Devuelve el nombre, apellidos y edad."""
    nombre = input("Dame tu nombre: ")
    apellidos = input("Dame tus apellidos: ")
    edad = int(input("Dame tu edad: "))
    return nombre, apellidos, edad

help(pide_datos_persona)

