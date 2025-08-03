def fibonacci(n):
    if n==1 or n==2:
        return 1
    elif n>2:
        return fibonacci(n-1)+fibonacci(n-2)

a=int(input('Dame un entero positivo: '))
print(fibonacci(a))
