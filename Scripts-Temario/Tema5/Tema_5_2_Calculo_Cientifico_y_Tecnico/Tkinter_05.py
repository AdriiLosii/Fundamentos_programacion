#Rutina que cambia el color del fondo del widget
#declaración de la variable que mantiene el color actual.
colorN=0

def CambiaColores(event):
    colores=["azure","cadet blue","medium sea green","goldenrod","salmon","maroon","PeachPuff3","SteelBlue3"]
    colorM=len(colores)
    global colorN
    if colorN==colorM-1:
        colorN=0
    else:
        colorN+=1
    ventana.config(bg=colores[colorN])
lblimagen.bind('<Button-1>',CambiaColores) #Enlaza la etiqueta imagen con el clic del ratón