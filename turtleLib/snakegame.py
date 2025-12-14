from turtle import Turtle, Screen

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")

start_pos = [(0, 0), (-20, 0), (-40, 0)]
segments = []

for position in start_pos:
    new_seg = Turtle("square")
    new_seg.color("white")
    new_seg.goto(position)
    new_seg.penup()


game_is_on = True

while game_is_on:
    for seg in segments:
        seg.forward(20)





screen.exitonclick()