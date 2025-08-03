def resuelve_Hanoi(n,inicial,final,libre):
    if n==1:
        print('Mover disco superior de aguja ',inicial,' a ',final)
    else:
        resuelve_Hanoi(n-1,inicial,libre, final)
        print('Mover disco superior de aguja ',inicial,' a ',final)
        resuelve_Hanoi(n-1,libre, final,inicial)

resuelve_Hanoi(3,1,3,2)
