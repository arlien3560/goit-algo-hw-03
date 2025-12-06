import turtle


def koch_curve(t: turtle.Turtle, length: float, level: int) -> None:
    """Рекурсивно малює криву Коха."""
    if level == 0:
        t.forward(length)
    else:
        length /= 3
        koch_curve(t, length, level - 1)
        t.left(60)
        koch_curve(t, length, level - 1)
        t.right(120)
        koch_curve(t, length, level - 1)
        t.left(60)
        koch_curve(t, length, level - 1)


def koch_snowflake(t: turtle.Turtle, length: float, level: int) -> None:
    for _ in range(3):
        koch_curve(t, length, level)
        t.right(120)


def main():
    level = int(input("Введіть рівень рекурсії (0-6): "))
    
    # Налаштування вікна
    screen = turtle.Screen()
    screen.setup(800, 800)
    screen.title(f"Сніжинка Коха (рівень {level})")
    screen.bgcolor("white")
    
    t = turtle.Turtle()
    t.speed(0)
    t.pencolor("blue")
    
    t.penup()
    t.goto(-200, 120)
    t.pendown()
    
    koch_snowflake(t, 300, level)
    
    t.hideturtle()
    screen.mainloop()


if __name__ == "__main__":
    raise SystemExit(main())