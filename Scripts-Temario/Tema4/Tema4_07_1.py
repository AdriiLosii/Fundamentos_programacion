import os
def borrar_pantalla():
        if os.name == "posix":
            os.system ("clear")
        elif os.name == "ce" or os.name == "nt" or os.name == "dos":
            os.system ("cls")
def menu():
    opcion = 'x'
    while not ('a' <= opcion <= 'c'):
        borrar_pantalla()
        print("\tCajero automático:")
        print("\t\ta) Ingresar dinero")
        print("\t\tb) Sacar dinero")
        print("\t\tc) Consultar saldo")
        opcion = str.lower(input("\t\tElige una alternativa:"))
        if not 'a' <= opcion <= 'c':
            print("Elige una alternativa correcta: a, b o c:")
            input()
    return opcion

accion = menu()
print(accion)
