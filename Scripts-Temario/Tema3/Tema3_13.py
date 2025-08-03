import math

unNumero = int(input("Por favor deme un entero "))
if unNumero < 0:
    raise RuntimeError("Usted no puede usar un número negativo")
else:
    print(math.sqrt(unNumero))
