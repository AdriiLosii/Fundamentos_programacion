def suma_de_las_potencias(lista,n):
    suma_n = 0 # De momento la suma es cero
    for dato in lista:
        suma_n = suma_n + dato**n
# Al salir del bucle tenemos el resultado, que retornamos
    return suma_n

# Para probar el ejemplo anterior, crearé una lista
p = [1, 2, 3, 4]
n =int(input("Dame la potencia "))
resultado = suma_de_las_potencias(p,n)
print ("La lista es:", p)
print ("La suma de las potencias ",n, "de la lista es", resultado)
