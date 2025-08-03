from pylab import *
from sympy import *
suma=0
sumando=1
n=1
umbral=1e-11
while sumando > umbral:
    sumando=1./n**2
    suma=suma+sumando
    n=n+1
print ('umbral= %g' %umbral)
print ('valor calculado= %.15f' %suma)
# cálculo del valor exacto de la serie
n=symbols('n')
vex=Sum(1/n**2,(n,1,oo)).evalf()
print ('valor exacto= %.15f' %vex)
print ('diferencia= %.15f' %abs(vex - suma))