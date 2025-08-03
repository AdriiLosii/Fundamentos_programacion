from tkinter import *
ventana = Tk()
ventana.title("Un programa")
ventana.geometry("560x390")

#Creación de las variables
withEntry=15
usado=IntVar()
control=BooleanVar()
baterias=BooleanVar()
unidades = IntVar()
mensaje=StringVar()
total=DoubleVar()
precio=DoubleVar()
carac=StringVar()
modelo=StringVar()
colorN=0

#funciones
def comprobar(*args): #declaración de la función con los parámetros por defecto
    try:
        mensaje.set(" ") #limpiar la etiqueta del mensaje
        uni=int(unidades.get()) #Obtener los valores de las variables y convertirlos
        prec=float(precio.get()) #al tipo de dato
        total.set(round(float(prec*uni),2)) #Calcular el precio final y redondearlo
    except:
        mensaje.set("ERROR") #Mostrar el error
        total.set(0) # Dejar 0 en el total

#Muestra por que opciones está marcadas, cada vez que el usuario selecciona una
def Imprimir():
    print("Usado " + str(usado.get())) #Indica que opción está marcada
    print("Baterias "+ str(baterias.get())) #Muestra true o false si están marcadas las baterias
    print("Control " +str(control.get()))#Muestra true o false si están marcada la opción de control

#Si los campos tienen valores entoces LISTO y en otro caso indica completar
def Aceptar():
    if modelo.get()=="" or carac.get()=="" or unidades.get()=="" or precio.get()=="":
        mensaje.set("FALTA COMPLETAR") #Mostrar el error
    else:
        mensaje.set("LISTO") #Mostrar el error

def CambiaColores(event):
    colores=["azure","cadet blue","medium sea green","goldenrod","salmon","maroon","PeachPuff3","SteelBlue3"]
    colorM=len(colores)
    global colorN
    if colorN==colorM-1:
        colorN=0
    else:
        colorN+=1
    ventana.config(bg=colores[colorN])

#Pone un valor por defecto
usado.set(1)

#Indicar seguimiento de las variables
unidades.trace('w',comprobar)
precio.trace('w',comprobar)

#Creamos la etiqueta y la ponemos en la ventana
lblFicha = Label(ventana, text="Ficha Técnica", font=("Arial Bold", 15),bg="plum3", fg="grey45")
lblPresenta = Label(ventana, text="Datos más importantes del personaje", font=("Arial Bold", 15))
imagen = PhotoImage(file="NAO-OJOS.gif")
lblimagen = Label(ventana, image=imagen,bg="grey")
lblNombre = Label(ventana, text="Nombre", font=("Arial Bold", 10), fg="RoyalBlue2")
txtModelo = Entry(ventana,width=withEntry,fg="blue2",textvariable=modelo)
lblCarac = Label(ventana, text="Características", font=("Arial Bold", 10), fg="RoyalBlue2")
txtCarac = Entry(ventana,width=withEntry,fg="blue2",textvariable=carac)
lblUni = Label(ventana, text="Unidades", font=("Arial Bold", 10), fg="RoyalBlue2")
txtUni = Entry(ventana,width=withEntry,fg="blue2",textvariable=unidades)
lblPrecio= Label(ventana, text="Precio", font=("Arial Bold", 10), fg="RoyalBlue2")
txtPrecio = Entry(ventana,width=withEntry,fg="blue2",textvariable=precio)
lblTotalE= Label(ventana, text="Total", font=("Arial Bold", 10), fg="RoyalBlue2")
txtTotal= Entry(ventana, width=withEntry,text="", fg="blue2",textvariable=total)
lblMensaje= Label(ventana, text="Precio", width=withEntry*2, font=("Arial Bold", 10),textvariable=mensaje, fg="red",bg="pink")

#Nuevas etiquetas para los radio button
optNuevo=Radiobutton(ventana, text="Nuevo", font=("Arial Bold", 9),variable=usado,value=1,command=Imprimir)
optSemi=Radiobutton(ventana, text="Semi", font=("Arial Bold", 9),variable=usado,value=2,command=Imprimir)
optUsado=Radiobutton(ventana, text="Usado", font=("Arial Bold", 9),variable=usado,value=3, command=Imprimir)

#Nuevas estiquetas paras los check
chkControl=Checkbutton(ventana, text="Control", font=("Arial Bold", 9),variable=control, command=Imprimir)
chkBaterias=Checkbutton(ventana, text="Baterias", font=("Arial Bold", 9),variable=baterias, command=Imprimir)
btnAceptar = Button(ventana,text="Aceptar",width=10,fg="red",command=Aceptar)
btnSalir = Button(ventana,text="Salir",width=10,fg="red", command=ventana.quit)

#mostramos las etiquetas
lblFicha.grid(row=0,column=1,columnspan=3,padx=3,pady=5,ipadx=3,ipady=3)
lblPresenta.grid(row=1,columnspan=4)
lblimagen.grid(column=0,row=2,columnspan=2,rowspan=10,padx=10,pady=10,ipadx=3,ipady=3)
lblNombre.grid(row=3,column=2,sticky=W)
txtModelo.grid(row=3,column=3,sticky=W)
lblCarac.grid(row=4,column=2,sticky=W)
txtCarac.grid(row=4,column=3,sticky=W)
lblUni.grid(row=5,column=2,sticky=W)
txtUni.grid(row=5,column=3,sticky=W)
lblPrecio.grid(row=6,column=2,sticky=W)
txtPrecio.grid(row=6,column=3,sticky=W)
lblTotalE.grid(row=7,column=2,sticky=W)
txtTotal.grid(row=7,column=3,sticky=W)
lblMensaje.grid(row=8,column=2,columnspan=2,pady=5)
optNuevo.grid(row=9,column=2,sticky=W)
optSemi.grid(row=9,column=3,sticky=W)
optUsado.grid(row=9,column=4,sticky=W)
chkControl.grid(row=10,column=2,sticky=W)
chkBaterias.grid(row=10,column=3,sticky=W)
btnAceptar.grid(row=11,column=2)
btnSalir.grid(row=11,column=3)

lblimagen.bind('<Button-1>',CambiaColores)

ventana.mainloop()
ventana.destroy()
