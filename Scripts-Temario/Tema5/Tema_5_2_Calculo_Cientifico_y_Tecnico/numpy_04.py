from pylab import *
x=arange(1,11)
y=array([8,6,9,4,7,2,6,1,2,3], dtype='float')

p= polyfit(x, 1.0/y, 1)
plot(x,y,'go', x, 1.0/(p[0]*x+p[1]), 'b--')
show()