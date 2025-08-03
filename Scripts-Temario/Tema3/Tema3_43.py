n = int(input ("Introduce numero de elementos: "))
i = 0
media = 0.0
producto = 1.0
while i < n: 
    xi = float(input("Introduce elemento: ")) 
    media = media + xi 
    producto = producto * xi 
    i = i + 1
media = media / n
print ("Media=", media)
print ("Producto=", producto)