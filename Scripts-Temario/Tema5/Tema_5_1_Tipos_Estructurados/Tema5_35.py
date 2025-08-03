a=[]
for i in range(3):
    a.append([0]*2)
a[0][0]=3.1
a[0][1]=-1.0
a[1][0]=0.0
a[1][1]=-0.1
a[2][0]=7.0
a[2][1]=5.3
for fila in a:
    for elemento in fila:
        print (elemento, end =' ')
    print()
