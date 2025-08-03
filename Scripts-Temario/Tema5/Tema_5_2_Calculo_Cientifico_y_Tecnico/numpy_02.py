from pylab import *
x=arange(1,11);
y=array([8,6,9,4,7,2,6,1,2,3], dtype='float')
p=polyfit(log(x),log(y),1)
plot(x,y,'go', x, exp(p[1])*x**p[0], 'b--')
show()