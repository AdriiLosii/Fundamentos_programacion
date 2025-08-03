import math
unNumero = int(input("Por favor deme un entero "))
try:
    print(math.sqrt(unNumero))
except:
    print("Valor incorrecto para la raíz cuadrada")
    print("Se usa el valor absoluto en sustitución")
    print(math.sqrt(abs(unNumero)))

