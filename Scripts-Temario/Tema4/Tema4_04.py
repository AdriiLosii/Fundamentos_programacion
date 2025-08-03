from math import sin,pi

def cubo (x):
	return x**3

def xsin (x):
	return x * sin(cubo(x))

x=float(input('dame el valor del ángulo '))

print(xsin(x*pi/180))
