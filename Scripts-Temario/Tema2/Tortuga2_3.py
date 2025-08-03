# -*- coding: utf-8 -*-
"""
Created on Fri May  4 11:57:48 2018

@author: Administrador
"""

from turtle import Screen, Turtle

#Creamos una pantalla
pantalla = Screen()
#Dimensionamos la pantalla
pantalla.setup(425,225)
pantalla.screensize(400,200)

#Creamos una tortuga
tortuga=Turtle()
tortuga.forward(100)
tortuga.left(90)
tortuga.forward(100)
tortuga.left(90)
tortuga.forward(100)
tortuga.left(90)
tortuga.forward(100)

tortuga.penup()
tortuga.right(90)
tortuga.forward(100)
tortuga.pendown()

tortuga.forward(100)
tortuga.left(90)
tortuga.forward(100)
tortuga.left(90)
tortuga.forward(100)
tortuga.left(90)
tortuga.forward(100)

#Esperamos hasta que el usuario cierra la ventana
pantalla.exitonclick()
