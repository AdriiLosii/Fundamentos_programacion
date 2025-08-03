def es_perfecto(n):
    sumatorio=0
    if n==1:
          return True
    for i in range (1,n//2+1):
        if n%i==0:
            sumatorio+=i
    return sumatorio==n

print(1,'es perfecto')
for i in range(2,100001,2):
    if es_perfecto(i):
      print(i,'es perfecto')

