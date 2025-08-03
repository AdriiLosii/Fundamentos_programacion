def es_perfecto(n):
    sumatorio=0
    if n==1:
          return True
    for i in range (1,n//2+1):
        if n%i==0:
            sumatorio+=i
    return sumatorio==n

x=int(input('dame el valor del número '))
      
if es_perfecto(x):
      print('es perfecto')
else:
      print('NO es perfecto') 
