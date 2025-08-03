#importamos el paquete
from tkinter import *
from sys import platform
#Creamos una ventana
ventana = Tk()
#establecemos el título de la ventana
ventana.title("Un programa diferente")
#Establecemos el tamaño de la ventana
ventana.geometry("400x400")
#Mostramos un icono en la ventana

if ( platform.startswith('win')): 
    ventana.iconbitmap('icon.ico')
else:
    logo = PhotoImage(file='robot.gif')
    ventana.call('wm', 'iconphoto', ventana._w, logo)
#mostramos la ventana
ventana.mainloop()