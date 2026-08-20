'''
Crear un juego Pong usando programación orientada a objetos.

El programa debe:
- Crear una ventana con turtle.
- Crear dos paletas controladas por teclado.
- Crear una pelota que se mueva y rebote.
- Detectar colisiones.
- Crear un marcador.

Cada elemento del juego será una clase independiente.
'''

import turtle
import random

# ==================================================
# CLASE PALETA
# ==================================================

class Paleta(turtle.Turtle):
    '''
    Representa una paleta del juego. Se encarga de:
    - Crear la paleta.
    - Cambiar su posición.
    '''

    def __init__(self, posicion):

        super().__init__() # Llama al constructor de Turtle.

        self.shape("square")
        self.color("white")
        self.shapesize(
            stretch_wid=5,
            stretch_len=1
        )
        self.penup()
        self.goto(posicion)

    def subir(self):

        nueva_y = self.ycor() + 20

        if nueva_y < 250:
            self.sety(nueva_y)

    def bajar(self):

        nueva_y = self.ycor() - 20

        if nueva_y > -250:
            self.sety(nueva_y)

# ==================================================
# CLASE PELOTA
# ==================================================

class Pelota(turtle.Turtle):
    '''
    Representa la pelota. Se encarga de:
    - Moverse.
    - Cambiar dirección.
    '''

    def __init__(self):

        super().__init__()

        self.shape("circle")
        self.color("white")
        self.penup()
        self.goto(0,0)

        self.velocidad_x = random.choice([-3,3])
        self.velocidad_y = random.choice([-3,3])

    def mover(self):

        self.goto(
            self.xcor() + self.velocidad_x,
            self.ycor() + self.velocidad_y
        )


    def rebotar_vertical(self):

        self.velocidad_y *= -1


    def rebotar_horizontal(self):

        self.velocidad_x *= -1


    def reiniciar(self):

        self.goto(0,0)

        self.velocidad_x *= -1

# ==================================================
# CLASE MARCADOR
# ==================================================

class Marcador(turtle.Turtle):
    '''Controla los puntos del juego.'''

    def __init__(self):

        super().__init__()

        self.puntos1 = 0
        self.puntos2 = 0

        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0,260)

        self.actualizar()

    def actualizar(self):

        self.clear()

        self.write(
            f"{self.puntos1}        {self.puntos2}",
            align="center",
            font=("Arial",24,"normal")
        )

    def punto_jugador1(self):

        self.puntos1 += 1

        self.actualizar()

    def punto_jugador2(self):

        self.puntos2 += 1

        self.actualizar()

# ==================================================
# CLASE JUEGO
# ==================================================

class Juego:
    ''' Coordina todos los elementos del juego.'''

    def __init__(self):

        self.ventana = turtle.Screen()
        self.ventana.title("Pong")
        self.ventana.bgcolor("black")
        self.ventana.setup(
            width=800,
            height=600
        )

        self.paleta1 = Paleta(
            (-350,0)
        )

        self.paleta2 = Paleta(
            (350,0)
        )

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

        self.ventana.onkeypress(
            self.paleta2.subir,
            "i"
        )

        self.ventana.onkeypress(
            self.paleta2.bajar,
            "n"
        )


    def comprobar_colisiones(self):

        # Rebote arriba y abajo

        if self.pelota.ycor() > 290:
            self.pelota.rebotar_vertical()


        if self.pelota.ycor() < -290:
            self.pelota.rebotar_vertical()

        # Choque con paleta izquierda

        if (
            self.pelota.xcor() < -330 and
            self.pelota.ycor()
            < self.paleta1.ycor()+50 and
            self.pelota.ycor()
            > self.paleta1.ycor()-50
        ):

            self.pelota.rebotar_horizontal()

        # Choque con paleta derecha

        if (
            self.pelota.xcor() > 330 and
            self.pelota.ycor()
            < self.paleta2.ycor()+50 and
            self.pelota.ycor()
            > self.paleta2.ycor()-50
        ):

            self.pelota.rebotar_horizontal()

    def comprobar_puntos(self):

        if self.pelota.xcor() > 400:

            self.marcador.punto_jugador1()

            self.pelota.reiniciar()

        if self.pelota.xcor() < -400:

            self.marcador.punto_jugador2()

            self.pelota.reiniciar()

    def actualizar(self):

        self.pelota.mover()

        self.comprobar_colisiones()

        self.comprobar_puntos()

        self.ventana.ontimer(
            self.actualizar,
            10
        )


# ==================================================
# PROGRAMA PRINCIPAL
# ==================================================

juego = Juego()

juego.controles()

juego.actualizar()

turtle.mainloop()