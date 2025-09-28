from turtle import Turtle,Screen
from random import *

screen=Screen()
new_turtles=Turtle()
screen.title("turtle race")

is_race_on=False

screen.setup(width=500, height=400)
user_bet=screen.textinput("make your bet","which turtle win the rase?enter your color:" )


colors=["red","blue","green","purple","yellow","orange"]
y_positions=[-70,-40,-10,20,50,80]

all_turtles=[]

for i in range(0,6):
    new_turtles= Turtle(shape="turtle")
    new_turtles.color(colors[i])

    new_turtles.penup()
    new_turtles.goto(x=-230,y=y_positions[i])
    all_turtles.append(new_turtles)
    

if user_bet:
    is_race_on=True
    
    
while is_race_on:
    
    for turtle in all_turtles:
        
        if turtle.xcor()>230:
            is_race_on=False
            winning_color=turtle.pencolor()
            
            if winning_color==user_bet:
              print(f"you are won.the winner color is {winning_color}")
            
            else:
                print(f"you are lost.the winner color is {winning_color}")
        rand_distance=randint(0, 10)
        turtle.forward(rand_distance)
        
        
        
        
        

screen.exitonclick()