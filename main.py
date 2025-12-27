from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

def play_game():
    screen = Screen()
    screen.setup(width=600, height=600)
    screen.title("Snake Game")
    screen.bgcolor("black")
    screen.tracer(0)


    snake = Snake()
    food = Food()
    score = Scoreboard()

    screen.listen()
    screen.onkey(snake.up,"Up")
    screen.onkey(snake.down,"Down")
    screen.onkey(snake.left,"Left")
    screen.onkey(snake.right,"Right")
    game_over = False


    while not game_over:
        screen.update()
        time.sleep(0.15)
        snake.move()

        if snake.head.distance(food) < 20:
            food.refresh()
            snake.extend()
            score.increase_score()


        if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
            score.reset()
            snake.reset()
            # score.game_over()
            # game_over = True

        for turtle in snake.turtles[1:]:
            if snake.head.distance(turtle) < 18:
                score.reset()
                snake.reset()
                # score.game_over2()
                # game_over = True
    more = screen.textinput(title="another round?", prompt="new game? y or n")
    if more == "y" or more.lower == "y":
        screen.clear()
        screen.bgcolor("black")
        screen.tracer(0)
        play_game()

    else:
        screen.clear()
        screen = Screen()
        screen.setup(width=600, height=600)
        screen.title("Snake Game")
        screen.bgcolor("black")
        score.game_close()  # Show closing message
        time.sleep(2)
        screen.bye()
play_game()
























