from sympy import *
x,y,z=symbols('x y z')
f=x**2-3 # define f(x)
print(f.subs(x, 1)) # calcula f(1)=-2
print(f.subs({x:1})) # calcula f(1)= -2
print(f.subs(x, sin(y))) # calcula f(sin(y))= sin(y)**2-3
g=2*x-3*y+4*z # define g(x,y,z)
print(g.subs([(x,1), (y,3), (z,2)])) # calcula g(1,3,2)=1
