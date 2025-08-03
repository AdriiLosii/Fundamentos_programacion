
i="2"

#if type(i) != int:
#    raise TypeError ("i debe ser del tipo int")

if type(i) not in (int, float, complex):
    raise TypeError ("i debe ser numérico")