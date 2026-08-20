import turtle
import random


class Paleta(turtle.Turtle):

    def __init__(self, posicion):
        super().__init__()

        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(posicion)


    def subir(self):
        self.sety(self.ycor() + 20)


    def bajar(self):
        self.sety(self.ycor() - 20)



class Pelota(turtle.Turtle):

    def __init__(self):
        super().__init__()

        self.shape("circle")
        self.color("white")
        self.penup()

        self.velocidad_x = 3
        self.velocidad_y = 3


    def mover(self):

        self.goto(
            self.xcor() + self.velocidad_x,
            self.ycor() + self.velocidad_y
        )


    def rebotar_vertical(self):
        self.velocidad_y *= -1


    def rebotar_horizontal(self):
        self.velocidad_x *= -1



class Marcador:

    def __init__(self):
        self.jugador1 = 0
        self.jugador2 = 0


    def punto_jugador1(self):
        self.jugador1 += 1


    def punto_jugador2(self):
        self.jugador2 += 1



class Juego:

    def __init__(self):

        self.ventana = turtle.Screen()
        self.ventana.bgcolor("black")
        self.ventana.setup(800,600)


        self.paleta1 = Paleta((-350,0))
        self.paleta2 = Paleta((350,0))

        self.pelota = Pelota()

        self.marcador = Marcador()



    def controles(self):

        self.ventana.listen()

        self.ventana.onkeypress(
            self.paleta1.subir,
            "w"
        )

        self.ventana.onkeypress(
            self.paleta1.bajar,
            "x"
        )


    def actualizar(self):

        self.pelota.mover()


        # Paredes

        if self.pelota.ycor() > 290:
            self.pelota.rebotar_vertical()


        if self.pelota.ycor() < -290:
            self.pelota.rebotar_vertical()



        # Punto

        if self.pelota.xcor() > 400:

            self.marcador.punto_jugador1()

            self.pelota.goto(0,0)



        self.ventana.ontimer(
            self.actualizar,
            10
        )



juego = Juego()

juego.controles()

juego.actualizar()

turtle.mainloop()