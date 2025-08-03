def es_perfecto(n):
    if n==1:
        return True
    sumatorio=0
    for i in range (1,n//2+1):
        if n%i==0:
            sumatorio+=i
    return sumatorio==n

def tabla_perfectos(m):
    for i in range(1,m+1):
        if es_perfecto(i):
            print(i, 'es perfecto')
            
x=int(input('dame el valor del número '))
      
tabla_perfectos(x)
