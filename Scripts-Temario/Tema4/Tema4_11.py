def pide_datos_persona():
    nombre2 = input("Dame tu nombre: ")
    apellidos2 = input("Dame tus apellidos: ")
    edad2 = int(input("Dame tu edad: "))
    return nombre2, apellidos2, edad2

nombre, apellidos, edad = pide_datos_persona()
print(nombre, apellidos, edad)
