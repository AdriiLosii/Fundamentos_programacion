# Tema3_31. Invocamos a una función, exactamente igual que con las funciones predefinidas, pero esta esta escrita por nosotros

def lee_entero():
    while True:
        entrada = input("Escribe un numero entero: ")
        try:
            entrada = int(entrada)
            return entrada
        except ValueError:
            print("La entrada es incorrecta: escribe un numero entero")


# Programa principal que llama a la función definida por nosotros
entero = lee_entero()
print(entero)
