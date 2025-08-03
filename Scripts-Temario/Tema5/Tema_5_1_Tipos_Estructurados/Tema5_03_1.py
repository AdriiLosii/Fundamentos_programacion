def esprimo(n,primos):
    es_primo=True
    i=0
    while primos[i]**2 <= n and es_primo:
        es_primo=(n%primos[i]!=0)
        i+=1
    if es_primo:
        primos.append(n)

print('programa pida un número y nos muestre por pantalla los números primos entre 2 y el que hemos introducido')
tope=-1
while tope<2:
    tope=int(input('Dame un numero entero positivo y >1 '))
primos=[2]
for n in range(3, tope+1,2):
    esprimo(n,primos)
print(primos)
