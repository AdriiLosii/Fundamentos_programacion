def lee_entero_positivo():
    numero = int(input("Dame un número positivo "))
    while numero < 0:
        print("El número debe ser positivo")
        numero = int(input("Dame un número positivo "))
    return numero

a = lee_entero_positivo()
print(a)
