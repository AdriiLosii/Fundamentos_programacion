def pide_datos_persona():
    def input_int(msg): #funcion privada de pide_datos_persona()
        print("hola, estoy dentro")
        return int(input(msg))
    
    nombre = input("Dame tu nombre: ")
    apellidos = input("Dame tus apellidos: ")
    edad = input_int("Dame tu edad, saleroso: ")
    return nombre, apellidos, edad

nombre, apellidos, edad = pide_datos_persona()
print(nombre, apellidos, edad)
a=input_int("hola")
