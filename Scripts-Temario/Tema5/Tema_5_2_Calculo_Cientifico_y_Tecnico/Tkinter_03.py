from tkinter import *
def confirmFunction():
    print('someone pressed the button')

win = Tk() # crea la ventana
nameLabel = Label(win, text='Name') # crea una etiqueta (label)
nameEntry = Entry(win) # crea un campo de entrada (entry)
confirmButton = Button(win, text='Confirm', command= confirmFunction) # crea un botón mostrando el texto “Confirm”
                # llama confirmFunction cuando se pulse el botón
# define las preferencias de distribución usando una malla
nameLabel.grid(row=0,column=0)
nameEntry.grid(row=0,column=1)
confirmButton.grid(row=1,columnspan=2) # ocupa 2 columnas

win.mainloop() # abre la venta y empieza a gestionar eventos