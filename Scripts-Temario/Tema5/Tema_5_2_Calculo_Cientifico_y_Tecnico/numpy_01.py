#from numpy import *
#from matplotlib.pyplot import *
from pylab import arange,array,polyfit,plot,polyval,show
x=arange(1,11)
y=array([8,6,9,4,7,2,6,1,2,3], dtype='float')
p=polyfit(x,y,5)

plot(x,y,'go',x,polyval(p,x),'b--')
show()
