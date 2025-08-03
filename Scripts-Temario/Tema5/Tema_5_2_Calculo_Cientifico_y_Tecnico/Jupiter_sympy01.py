#%%
from sympy import *
a = Rational(1,2)
a

# %%
print(a*2)
Rational(2)**50/Rational(10)**50

# %%
pi**2
pi.evalf()

# %%
(pi+exp(1)).evalf()
# %%
oo > 99999

# %%
x = Symbol('x')
y = Symbol('y')
x+y+x-y

# %%
(x+y)**2

# %%
((x+y)**2).expand()

# %%
((x+y)**2).subs(x, 1)

# %%
((x+y)**2).subs(x, y)

# %%
1/( (x+2)*(x+1) )

# %%
apart(1/( (x+2)*(x+1) ), x)

# %%
(x+1)/(x-1)

# %%
apart((x+1)/(x-1), x)
# %%
z = Symbol('z')
together(1/x + 1/y + 1/z)

# %%
together(apart((x+1)/(x-1), x), x)

# %%
together(apart(1/( (x+2)*(x+1) ), x), x)

# %%
limit(sin(x)/x, x, 0)

# %%
limit(x, x, oo)

# %%
limit(x**x, x, 0)

# %%
diff(sin(x), x)

# %%
diff(sin(2*x), x)

# %%
diff(tan(x), x)

# %%
limit((tan(x+y)-tan(x))/y, y, 0)

# %%
diff(sin(2*x), x, 1) #Derivada de orden 1
# %%
diff(sin(2*x), x, 2) #Derivada de orden 2

# %%
diff(sin(2*x), x, 3) #Derivada de orden 3

# %%
cos(x).series(x, 0, 10)

# %%
(1/cos(x)).series(x, 0, 10)

# %%
e = 1/(x + y)
s = e.series(x, 0, 5)
pprint(s) #imprime el resultado de manera mas legible

#%%
expr = sin(x)
expr.series(x, 3, 7)

# %%
