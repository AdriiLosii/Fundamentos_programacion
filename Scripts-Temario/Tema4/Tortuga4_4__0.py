from turtle import Screen, Turtle

def koch(tortuga,longitud,nivel):
    if nivel==0:
        tortuga.forward(longitud)
    else:
        koch(tortuga, longitud/3, nivel-1)
        tortuga.left(60)
        koch(tortuga, longitud/3, nivel-1)
        tortuga.right(120)
        koch(tortuga, longitud/3, nivel-1)
        tortuga.left(60)
        koch(tortuga, longitud/3, nivel-1)


nivel=int(input('Dame el nivel: '))
pantalla = Screen()
pantalla.setup(525,525)
pantalla.screensize(500,500)
pantalla.setworldcoordinates(0,-350,500,150)
tortuga=Turtle()
tortuga.speed(9)
koch(tortuga,400,nivel)
pantalla.exitonclick()
