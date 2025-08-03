from numpy import *
from pylab import *
x=linspace(0,2*pi,100)
y=sin(x)
xx=linspace(0,2*pi,100)
yy=interp(x,x,y)

plot(x, y, 'go', xx, yy, 'b--')
show()