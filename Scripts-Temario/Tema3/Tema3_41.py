n=-1
while n<2:
    n=int(input('Dame un numero entero positivo y >1 '))

divisor=2 #asi elimino todos los pares
es_primo=(n%divisor!=0)

print('Pruebo con divisor ',divisor)
divisor=3

"""
#no hace falta probar con los divisores entre 2 y n-1. Basta probar hasta n//2
while divisor <= n//2 and es_primo:
    print("pruebo con el divisor",divisor)
    es_primo=(n%divisor!=0)
    divisor+=2
"""

while divisor < n**0.5 and es_primo:
    print('Pruebo con divisor ',divisor)
    es_primo=(n%divisor!=0)
    divisor+=2
    

if es_primo:
    print('El numero %d SI es un numero primo '%n)
else:
    print('El numero %d NO es un numero primo '%n)
