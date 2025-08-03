from sympy import *

x=symbols('x')
a=integrate(x,(x,0,1)) #------> devuelve 1/2
print(type(a)) #------------> sympy.core.numbers.Half
print(a.evalf()) #---------------------------> devuelve 0.5
print(pi.evalf())
print(pi.evalf(30))
print(sqrt(8))
#expr.coeff(x, n)  
expr = 3 * x**3 + 7* x**2 + 4
print(expr.coeff(x, 2))