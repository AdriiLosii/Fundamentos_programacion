a=[None]*3
for i in range(3):
    a[i]=[1.0]*2
a[0][0]=3.1
a[0][1]=-1.0
a[1][0]=0.0
a[1][1]=-0.1
a[2][0]=7.0
a[2][1]=5.3
for i in range(3):
    for j in range(2):
        print (a[i][j],end=' ')
    print()