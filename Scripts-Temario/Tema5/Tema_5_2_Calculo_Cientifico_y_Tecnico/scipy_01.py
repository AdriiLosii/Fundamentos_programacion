from numpy import *
from matplotlib.pyplot import *
from scipy.interpolate.interpolate import interp1d
x=linspace(0, 2*pi,10)
y=sin(x)
f=interp1d(x, y, 'cubic')
xx=linspace(0,2*pi, 100);
yy=f(xx)
plot(x, y, 'b*', xx, yy, 'g-')
show()