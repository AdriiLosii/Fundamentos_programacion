def fact(x):
    if x < 2:
        return 1
    else:
        f = 1
        for i in range(2,x+1):
            f = f*i
        return f

n = int(input("Introduce n: "))

for i in range(n+1):
    print ("Factorial de ", i, " es ",fact(i))

"""    
from math import factorial 
for i in range(n+1):
    print ("Math: factorial de ", i, " es ", factorial(i))
"""