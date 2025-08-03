#%%
from sympy import *
x = Symbol('x')
y = Symbol('y')
# %%
# Matriz identidad 2x2
Matrix([[1,0], [0,1]])

# %%
A = Matrix([[1,x], [y,1]])
A
# %%
A**2

# %%
M = Matrix([[1, -1, 2], [3, 4, 1]])
N = Matrix([1, 2, 3])
M*N

# %%
C=M.row_insert(1,Matrix([[3,6,9]]))
C #inserta una fila

# %%
D = M.col_insert(0, Matrix([7,4]))
D

# %%
M.col_del(0) #borra una columna
M

# %%
M.row_del(-1)
M

# %%
M = Matrix([[1, -1], [3, 4]])
N = Matrix([[1, 2],[5, 3]])
M+N

# %%
M-N

# %%
M**2

# %%
M**-1

# %%
M.T

# %%
M.det()

# %%
zeros(2,3)

# %%
# Multiplico la matriz identidad por x
M = eye(3) * x
M

# %%
# Substituyo x por 4 en la matriz
M.subs(x, 4)

# %%
# Substituyo la variable x por y en la matriz
M.subs(x, y)

# %%
def f(x):
    return 1.5*x**2

eye(3).applyfunc(f)

# %%
M = Matrix(( [1, 2, 3], [3, 6, 2], [2, 0, 1] ))
M.det() # Determinante de la matriz

# %%
M.inv() # Matriz inversa

# %%
M[1,2] = x       #Substituyo algunos
M[2,1] = 2*x     #elementos de la
M[1,1] = sqrt(x) #matriz
M

# %%
M = Matrix([[3,-2,4,-2], [5,3,-3,-2], [5,-2,2,2], [5,-2,-3,3]])
M.eigenvals()

# %%
M.eigenvects() #autovectores
P, D = M.diagonalize()
P

# %%
D #devuelve la mat. M diagonalizada

# %%
from sympy.plotting import plot
plot((x**2,(x,-6,6)),(x,(x,-5,5)))

# %%
plot(sin(2*sin(2*sin(x))))

#%%
A = Matrix([ [2, 3, 5], [3, 6, 2], [8, 3, 6] ]) # Matriz 3x3
x = Matrix(3,1,[3,7,5]) # Matriz 1x3
b = A*x
# Resuelvo el sistema por LU
soln = A.LUsolve(b)
soln
