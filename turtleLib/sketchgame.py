import turtle as t

tut = t.Turtle()
screen = t.Screen()

def move_forward():
    tut.forward(10)

def move_back():
    tut.back(10)

def move_right():
    tut.right(10)

def move_left():
    tut.left(10)

def clr_return():
    tut.clear()
    tut.penup()
    tut.home()
    tut.pendown()


screen.listen()
screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_back)
screen.onkey(key="d", fun=move_right)
screen.onkey(key="a", fun=move_left)
screen.onkey(key="c", fun=clr_return)

screen.exitonclick()