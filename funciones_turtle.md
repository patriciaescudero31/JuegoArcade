# Librería Turtle (Python)

## ¿Qué usarás realmente en Pong?

Para crear el juego Pong con `turtle` necesitarás principalmente estos métodos:

| Método         | Para qué sirve                             | Ejemplo                           |
| -------------- | ------------------------------------------ | --------------------------------- |
| `Screen()`     | Crear la ventana del juego                 | `ventana = turtle.Screen()`       |
| `title()`      | Cambiar el título de la ventana            | `ventana.title("Pong")`           |
| `bgcolor()`    | Cambiar el color del fondo                 | `ventana.bgcolor("black")`        |
| `setup()`      | Cambiar el tamaño de la ventana            | `ventana.setup(800,600)`          |
| `Turtle()`     | Crear un objeto que podemos mover          | `pelota = turtle.Turtle()`        |
| `shape()`      | Cambiar la forma del objeto                | `pelota.shape("circle")`          |
| `color()`      | Cambiar el color del objeto                | `pelota.color("white")`           |
| `shapesize()`  | Cambiar el tamaño del objeto               | `paleta.shapesize(5,1)`           |
| `penup()`      | Mover el objeto sin dibujar líneas         | `objeto.penup()`                  |
| `pendown()`    | Activar el dibujo al moverse               | `objeto.pendown()`                |
| `goto(x,y)`    | Colocar un objeto en una posición concreta | `pelota.goto(0,0)`                |
| `setx()`       | Cambiar solo la posición horizontal        | `pelota.setx(100)`                |
| `sety()`       | Cambiar solo la posición vertical          | `paleta.sety(50)`                 |
| `xcor()`       | Saber la posición X actual                 | `pelota.xcor()`                   |
| `ycor()`       | Saber la posición Y actual                 | `pelota.ycor()`                   |
| `hideturtle()` | Ocultar la forma del objeto                | `marcador.hideturtle()`           |
| `showturtle()` | Mostrar la forma del objeto                | `objeto.showturtle()`             |
| `write()`      | Escribir texto en pantalla                 | `marcador.write("0 - 0")`         |
| `clear()`      | Borrar dibujos o textos de una Turtle      | `marcador.clear()`                |
| `listen()`     | Activar la escucha del teclado             | `ventana.listen()`                |
| `onkeypress()` | Ejecutar una función al pulsar una tecla   | `ventana.onkeypress(funcion,"w")` |
| `ontimer()`    | Ejecutar una función después de un tiempo  | `ventana.ontimer(funcion,10)`     |
| `mainloop()`   | Mantener la ventana abierta                | `ventana.mainloop()`              |
