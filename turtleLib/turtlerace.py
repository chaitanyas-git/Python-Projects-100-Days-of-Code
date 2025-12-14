import turtle as t
import random

is_race_on = False
screen = t.Screen()
screen.setup(500, 400)  #(width,height)
bet = screen.textinput(title="Make your bet.", prompt="which turtle will win ?? Enter a colour: ")
print(bet)
colour = ["red", "blue", "green", "purple", "yellow", "orange"]
y_pos = [-70, -40, -10, 20, 50, 80]
all_turtles = []

for turtle_index in range(0, 6):
    new_turtle = t.Turtle(shape="turtle")
    new_turtle.color(colour[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y_pos[turtle_index])
    all_turtles.append(new_turtle)

if bet:
    is_race_on = True

while is_race_on:

    for turtle in all_turtles:
        if turtle.xcor() > 230 :
            is_race_on = False
            winning_colour = turtle.pencolor()
            if winning_colour == bet:
                print(f"You've won !! The {winning_colour} turtle is the winner.")
            else:
               print(f"You've lost ! The {winning_colour} turtle is the winner.")
        random_dist = random.randint(0, 10)
        turtle.forward(random_dist)



screen.exitonclick()