from math import sqrt
def area_triangulo(a,b,c):
    #global s
    s = (a+b+c)/2.0
    return sqrt(s*(s-a)*(s-b)*(s-c))

area = area_triangulo(1,3,2.5)
print(area)
print(s)