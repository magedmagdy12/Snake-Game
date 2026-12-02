from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.color("white")
        self.penup()
        self.goto(0,250)
        self.hideturtle()
        self.update_scoreboard() # احنا دايما بنادي على الميثودز من ال اينيت ميثود

    def update_scoreboard(self):
        self.write(f"score : {self.score}", align="center", font=("arial",40,"normal"))
    
    def increase_score(self):
        self.score+=1
        self.clear()# عشان نمسح الرقم القديم ويتكتب الرقم الجديد
        self.update_scoreboard()

    def game_over(self):
        self.screen.bgcolor("red")
        self.goto(0,0)
        self.write(f"Game over\nYour Score: {self.score}",align="center",font=("arial",40,"normal"))



    