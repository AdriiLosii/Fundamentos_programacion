#%%
from sympy import *
x = Symbol('x')
y = Symbol('y')
integrate(6*x**5, x) # indefinida
# %%
integrate(sin(x), x)

# %%
integrate(log(x), x)

# %%
integrate(2*x + sinh(x), x)

# %%
integrate(x**3, (x, -1, 1))

# %%
integrate(sin(x),(x,0,pi/2))

# %%
integrate(cos(x),(x,-pi/2,pi/2))

# %%
integrate(exp(-x), (x, 0, oo))

# %%
integrate(log(x), (x, 0, 1))

# %%
integ = Integral(sin(x)**2/x**2, (x, 0, oo))
integ.evalf()

# %%
# Una ecuación, resolver x
solve(x**4 - 1, x)

# %%
# Sistema de dos ecuaciones. Resuelve x e y
solve([x+5*y-2,-3*x+6*y-15],[x,y])
# %%
