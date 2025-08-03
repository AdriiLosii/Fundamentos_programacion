from math import factorial
def fact(x):
    if x < 2:
        return 1
    else:
        f = 1
        for i in range(x,1,-1):
            f = f*i
        return f
def combinaciones(n,k):
    return fact(n)/(fact(n-k)*fact(k))

n = int(input("Introduce n: "))
k = int(input("Introduce k: "))
print('Las combinaciones de %d elementos tomados de %d en %d son %5.2f' %(n,k,k,combinaciones (n,k)))
print('Las combinaciones de %d elementos tomados de %d en %d son %5.2f' %(n,k,k,factorial(n)/(factorial(n-k)*factorial(k))))