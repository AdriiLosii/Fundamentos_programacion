#Tkinter_02
from tkinter import *
ventana = Tk()
ventana.title("Un programa diferente")
ventana.geometry("650x650")
ventana.config(bg="azure")
lblFicha = Label(ventana, text="Ficha Técnica",\
     font=("Arial Bold",20),bg="grey",fg="black").pack()
lblPresenta = Label(ventana, \
    text="Datos más importantes del personaje ",\
     font=("Arial Bold", 15), fg="red").pack()
imagen = PhotoImage(file="NAO-OJOS.gif")
lblimagen = Label(ventana, image=imagen)
lblimagen.pack()
lblModelo = Label(ventana, text="Modelo",\
     font=("Arial Bold", 10)).pack()
txtModelo = Entry(ventana,width=10).pack()
lblCarac = Label(ventana, text="Características",\
     font=("Arial Bold", 10)).pack()
txtCarac = Entry(ventana,width=30).pack()
lblUni = Label(ventana, text="Unidades",\
     font=("Arial Bold", 10)).pack()
txtUni = Entry(ventana,width=10).pack()
lblPrecio= Label(ventana, text="Precio",\
     font=("Arial Bold", 10)).pack()
txtPrecio = Entry(ventana,width=10).pack()
btnAceptar = Button(ventana,text="Aceptar",\
    width=10,fg="red").pack(side=RIGHT)
btnSalir = Button(ventana,text="Salir",\
    width=10,fg="red",command=ventana.quit).pack(side=RIGHT)
ventana.mainloop()
ventana.destroy()

