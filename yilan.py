import turtle

from snake_game import DIRECTIONS, Game


def main():
    game = Game()
    screen = turtle.Screen()
    screen.title("Crazy Python")
    screen.setup(600, 600)
    screen.bgcolor("black")
    screen.tracer(0)

    def sprite(shape, color):
        item = turtle.Turtle(shape)
        item.penup()
        item.color(color)
        return item

    snake = [sprite("circle", "orange")]
    food = sprite("square", "red")
    score = sprite("square", "white")
    score.hideturtle()
    score.goto(0, 260)
    message = sprite("square", "white")
    message.hideturtle()

    def render(event):
        while len(snake) < len(game.body):
            snake.append(sprite("square", "purple"))
        for index, segment in enumerate(snake):
            if index < len(game.body):
                segment.goto(game.body[index])
                segment.showturtle()
            else:
                segment.hideturtle()

        if game.food is not None:
            food.goto(game.food)
            food.showturtle()
        else:
            food.hideturtle()
        score.clear()
        score.write(
            f"Puan: {game.score}   En yüksek: {game.high_score}",
            align="center",
            font=("Arial", 16, "normal"),
        )
        if event != "idle":
            message.clear()
        if event == "collision":
            message.write("Yeniden başlamak için bir yön tuşuna basın.", align="center")
        elif event == "win":
            message.write("Kazandınız!", align="center")
        screen.update()

    def tick():
        event = game.tick()
        render(event)
        if event != "win":
            screen.ontimer(tick, max(15, 50 - game.score // 10))

    for key in DIRECTIONS:
        screen.onkeypress(lambda key=key: game.steer(key), key)
    screen.onkeypress(screen.bye, "Escape")
    screen.listen()
    render("idle")
    screen.ontimer(tick, 50)
    screen.mainloop()


if __name__ == "__main__":
    main()
