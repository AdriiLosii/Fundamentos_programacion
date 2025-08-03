def minmax(a,b,c):
    if a<b:
        if a<c:
            min=a
        else:#c<=a y a<b
            min=c
    else:#b<=a
        if b<c:
            min=b
        else: #b<=a y b>=c
            min=c
      
    if a>b:
        if a>c:
            max=a
        else:#a>b y a<=c
            max=c
    else:#a<=b
        if b>c:
            max=b
        else:
            max=c

    return [min,max]


a=minmax(10,2,5)
print('El mínimo es ',a[0])
print('El máximo es ',a[1])
