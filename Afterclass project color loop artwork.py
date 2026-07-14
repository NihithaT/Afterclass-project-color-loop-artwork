import turtle

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Color Loop Artwork")

board = turtle.Turtle()
board.speed("fastest")
board.hideturtle()

petal_colors = ["cyan", "lime", "violet", "orange", "deeppink"]

def draw_petal(color):
    board.color(color)
    board.begin_fill()
    for j in range(4):
        board.forward(55)
        board.right(90)
    board.end_fill()

for i in range(36):
    draw_petal(petal_colors[i % len(petal_colors)])
    board.right(10)

turtle.done()