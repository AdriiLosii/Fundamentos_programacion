n = int(input("Numero entero: "))
a = n
digitos = 1
while a//10 != 0:
    # sent
    digitos = digitos + 1
    a = a//10   # Se modifica la variable a que se va reduciendo. En algún ciclo
                # el valor de a será menor que 10 y la condición a//10 != 0 será falsa
print(n, "tiene", digitos, "digitos")