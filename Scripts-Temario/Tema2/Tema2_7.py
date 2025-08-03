IVA=0.21
Precio_Producto=float(input("dame el precio del articulo sin IVA "))
precioIVA=Precio_Producto*IVA
print("El precio del IVA es", precioIVA, "€")
print("El precio final es", (precioIVA+Precio_Producto) ,"€")