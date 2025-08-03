from turtle import Screen, Turtle

# Creamos una pantalla
pantalla = Screen()
# Dimensionamos la pantalla
pantalla.setup(425, 225)
pantalla.screensize(400, 200)

# Creamos una tortuga
tortuga = Turtle()
tortuga.forward(100)
tortuga.left(90)
tortuga.forward(100)
tortuga.left(90)
tortuga.forward(100)
tortuga.left(90)
tortuga.forward(100)

# Esperamos hasta que el usuario cierra la ventana
pantalla.exitonclick()
