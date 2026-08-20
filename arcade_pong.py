'''
Reproduce el clásico juego de arcade Pong.

El programa debe:
- Crear una ventana con dos paletas y una pelota.
- Permitir mover las paletas usando el teclado.
- Hacer que la pelota se mueva y rebote.
- Detectar colisiones entre pelota y paletas.
- Crear un marcador con los puntos de cada jugador.

Para ello usamos la librería turtle, que permite crear objetos,
dibujarlos en pantalla y moverlos.
'''

import turtle  # Librería para crear gráficos, objetos y animaciones sencillas.
import random  # Librería para generar valores aleatorios.

# ==================================================
# 1. CREAR LA VENTANA DEL JUEGO
# ==================================================

ventana = turtle.Screen()  # Crea la ventana donde aparecerá el juego.

ventana.title("Pong")  # Cambia el título de la ventana.

ventana.bgcolor("black")  # Cambia el color del fondo.

ventana.setup(width=800, height=600)  # Define el tamaño de la ventana.

# ==================================================
# 2. CREAR LAS PALETAS
# ==================================================

paleta1 = turtle.Turtle()  # Crea la paleta del jugador izquierdo.

paleta1.shape("square")  # Cambia la forma del objeto a cuadrado.

paleta1.color("white")  # Cambia el color.

paleta1.shapesize(stretch_wid=5, stretch_len=1) # stretch_wid aumenta la altura y stretch_len aumenta la anchura.

paleta1.penup()  # Evita que dibuje líneas al moverse.

paleta1.goto(-350, 0)  # Coloca la paleta en el lado izquierdo.


paleta2 = turtle.Turtle()  # Crea la paleta del jugador derecho.

paleta2.shape("square")

paleta2.color("white")

paleta2.shapesize(stretch_wid=5, stretch_len=1)

paleta2.penup()

paleta2.goto(350, 0)

# ==================================================
# 3. MOVIMIENTO DE LAS PALETAS
# ==================================================

def subir(paleta):
    '''Recibe una paleta y aumenta su posición vertical.'''

    nueva_y = paleta.ycor() + 20  # ycor() obtiene la posición vertical actual.

    if nueva_y < 250:  # Evita que la paleta salga por arriba.
        paleta.sety(nueva_y)  # Cambia solo la posición Y.


def bajar(paleta):
    '''Recibe una paleta y disminuye su posición vertical.'''

    nueva_y = paleta.ycor() - 20

    if nueva_y > -250:  # Evita que la paleta salga por abajo.
        paleta.sety(nueva_y)

# ==================================================
# 4. CONTROLES DEL TECLADO
# ==================================================

ventana.listen()  # Activa la escucha del teclado.

# Jugador izquierdo: W sube y X baja.
ventana.onkeypress(lambda: subir(paleta1), "w")
ventana.onkeypress(lambda: bajar(paleta1), "x")

# Jugador derecho: I sube y N baja.
ventana.onkeypress(lambda: subir(paleta2), "i")
ventana.onkeypress(lambda: bajar(paleta2), "n")

# ==================================================
# 5. CREAR LA PELOTA
# ==================================================

pelota = turtle.Turtle()  # Crea un nuevo objeto para la pelota.

pelota.shape("circle")  # Le da forma circular.

pelota.color("white")

pelota.penup()

pelota.goto(0, 0)  # Coloca la pelota en el centro.

# ==================================================
# 6. CREAR EL MARCADOR
# ==================================================

# Variables que guardan los puntos de cada jugador:

puntos1 = 0
puntos2 = 0

marcador = turtle.Turtle()  # Creamos una Turtle para escribir texto.

marcador.hideturtle()  # Oculta la forma de la Turtle.

marcador.color("white")

marcador.penup()

marcador.goto(0, 260)  # Coloca el marcador arriba.


def escribir_marcador():
    '''Escribe la puntuación actual en pantalla.'''

    marcador.write(
        f"{puntos1}        {puntos2}",
        align="center",
        # align indica cómo se coloca el texto respecto al punto.
        # "center" hace que el texto quede centrado.

        font=("Arial", 24, "normal")
        # font define la letra:
        # Arial = tipo de letra.
        # 24 = tamaño.
        # normal = estilo.
    )


def actualizar_marcador():
    '''Borra el marcador antiguo y escribe el nuevo.'''

    marcador.clear()  # Borra el texto anterior.

    escribir_marcador()


def sumar_punto_jugador1():

    global puntos1  # Permite modificar una variable creada fuera.

    puntos1 += 1

    actualizar_marcador()


def sumar_punto_jugador2():

    global puntos2

    puntos2 += 1

    actualizar_marcador()


escribir_marcador()  # Muestra el marcador inicial.

# ==================================================
# 7. MOVIMIENTO DE LA PELOTA
# ==================================================

# La pelota empieza con una dirección aleatoria.:

velocidad_x = random.choice([-3, 3])
velocidad_y = random.choice([-3, 3])


def mover_pelota():

    global velocidad_x, velocidad_y

    # Mover pelota.

    pelota.goto(
        pelota.xcor() + velocidad_x,
        pelota.ycor() + velocidad_y
    )

    # Rebote con paredes superior e inferior.

    if pelota.ycor() > 290 or pelota.ycor() < -290:
        velocidad_y *= -1

    # Colisión con paleta izquierda.

    if (
        pelota.xcor() < -330 and
        pelota.xcor() > -350 and
        pelota.ycor() < paleta1.ycor() + 50 and
        pelota.ycor() > paleta1.ycor() - 50
    ):

        velocidad_x *= -1
        pelota.setx(-330)

    # Colisión con paleta derecha.

    if (
        pelota.xcor() > 330 and
        pelota.xcor() < 350 and
        pelota.ycor() < paleta2.ycor() + 50 and
        pelota.ycor() > paleta2.ycor() - 50
    ):

        velocidad_x *= -1
        pelota.setx(330)

    # Punto del jugador izquierdo.

    if pelota.xcor() > 400:

        sumar_punto_jugador1()
        pelota.goto(0, 0)

        velocidad_x = -3
        velocidad_y = random.choice([-3, 3])

    # Punto del jugador derecho.

    if pelota.xcor() < -400:

        sumar_punto_jugador2()
        pelota.goto(0, 0)

        velocidad_x = 3
        velocidad_y = random.choice([-3, 3])


    ventana.ontimer(mover_pelota, 10) # Ejecuta la función otra vez después de 10 milisegundos.

mover_pelota()

# ==================================================
# 8. MANTENER EL JUEGO ABIERTO
# ==================================================

ventana.mainloop() # Mantiene la ventana abierta para que el juego siga funcionando.