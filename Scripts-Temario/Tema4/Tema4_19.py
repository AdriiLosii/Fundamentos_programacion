a=1
def incrementa(p):
    global a #avisa de que a es global
    a=a+1   #modifica variable global a
    p=p+1
    return p
print(incrementa(2))
print(a)

