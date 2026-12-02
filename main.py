from turtle import Turtle ,Screen
import time
from snake import Snake
from food import Food
from score_board import Scoreboard
win=Screen()
win.bgcolor("black")
win.setup(800,800)
win.tracer(0)
win.title("Snake Game")
win.getcanvas().winfo_toplevel().attributes("-topmost", True)


food=Food()
sam=Snake()
score=Scoreboard()


game_on=True
while game_on:
    sam.move()
    win.update()
    time.sleep(0.1)
    win.listen()
    
    win.onkey(sam.up,"Up")
    win.onkey(sam.down,"Down")
    win.onkey(sam.right,"Right")
    win.onkey(sam.left,"Left")
    if sam.head.distance(food)<15: #المسافة بين الراس والطعام 
        food.appear()
        sam.extend()
        score.increase_score()
    if sam.head.xcor()>370 or sam.head.xcor()<-370 or sam.head.ycor()>370 or sam.head.ycor()<-370:
        game_on=False
        score.game_over()
    for segment in sam.turtles[:-1]: # الليستة كلها ماعدا اخر عنصر 
        if sam.head.distance(segment) <10: #المسافة بين الراس وقطعة من الذيل في الليستة 
            game_on=False
            score.game_over()
win.exitonclick()
# turtle.done()