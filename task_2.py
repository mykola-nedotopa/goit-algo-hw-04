import turtle


def draw_koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        draw_koch_curve(t, order - 1, size / 3)
        t.left(60)
        draw_koch_curve(t, order - 1, size / 3)
        t.right(120)
        draw_koch_curve(t, order - 1, size / 3)
        t.left(60)
        draw_koch_curve(t, order - 1, size / 3)

def draw_koch_snowflake(t, order, size):
    for _ in range(3):
        draw_koch_curve(t, order, size)
        t.right(120)


def main():
    level = int(input("Enter recursion level: "))

    screen = turtle.Screen()
    screen.title("Koch Snowflake")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-150, 90)
    t.pendown()

    draw_koch_snowflake(t, level, 300)

    screen.mainloop()


if __name__ == "__main__":
    main()
