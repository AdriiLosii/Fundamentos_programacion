# Determina si p1 es anagrama de p2

def es_anagrama (s1,s2):
    letras1={}
    letras2={}

    longitud =len(s1)
    if len(s1) !=len(s2):
        return False
    else:
        for i in range(longitud):
            ltr1=s1[i]
            ltr2=s2[i]
            if ltr1 not in letras1:
                letras1[ltr1]=1
            else:
                letras1[ltr1]=1
            if ltr2 not in letras2:
                letras2[ltr2]=1
            else:
                letras2[ltr2]=1
    return letras1==letras2

p1=str.strip(input("Dame una palabra: "))
p2=str.strip(input("Dame una palabra: "))
s1=str.lower(str.strip(p1))
s2=str.lower(str.strip(p2))
msg ="anagramas"
if es_anagrama(s1,s2):
    print("Son " + msg)
else:
    print("No son " + msg)
