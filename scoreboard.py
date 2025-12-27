from turtle import Turtle



class Scoreboard(Turtle):


    def __init__(self):
        super().__init__()
        with open("data") as data:
            self.high_score = int(data.read())
        self.score = 0
        self.color("white")
        self.penup()
        self.goto(x=0, y=270)
        self.hideturtle()
        self.update()

    def update(self):
        self.clear()
        self.write(f"Score : {self.score} High Score:{self.high_score}",align= "center", font = ("Arial", 24 , "normal"))

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("data", mode= "w") as data:
                data.write(f"{self.high_score}")
        self.score = 0
        self.update()

    # def game_over(self):
    #     self.goto(x=0, y=0)
    #     self.write("You hit the wall! \n  Game Over!", align="center", font=("Arial", 32, "normal"))
    #
    # def game_over2(self):
    #     self.goto(x=0, y=0)
    #     self.write("You hit your own tail! \n  Game Over!", align="center", font=("Arial", 32, "normal"))

    def game_close(self):
        self.goto(x=0, y=0)
        self.clear()
        self.write("Thank you for playing!\n   See you next time! " , align="center", font=("Arial", 32, "normal"))


    def increase_score(self):
        self.score += 1
        self.update()


