print('programa pida un número y nos muestre por pantalla los números primos entre 2 y el que hemos introducido')
tope=-1
while tope<2:
    tope=int(input('Dame un numero entero positivo y >2 '))


for n in range(2, tope+1):
    es_primo=True
    divisor=2
    while divisor <= n**0.5 and es_primo:
        es_primo=(n%divisor!=0)
        divisor+=1
    if es_primo:
        print(n,end=' ')

