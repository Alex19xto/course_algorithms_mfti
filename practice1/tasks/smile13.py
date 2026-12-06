from turtle import *
import math



def draw_circle(
        radius: float = 150,
        x: float = 0,
        y: float = 0,
        color_emoji: str = 'yellow'
):
    """Рисует окружность (правильный многоугольник) c центром в координатах x, y."""
    penup()
    goto(x, y - radius)
    setheading(0)
    pendown()

    begin_fill()
    steps = 100
    angle = 360 / steps
    step_length = 2 * math.pi * radius / steps
    for _ in range(steps):
        forward(step_length)
        left(angle)
    color(color_emoji)
    end_fill()
    color('black')


def draw_nose(
        radius: float,
        width_nose: int = 9
):
    penup()
    goto(0, radius * 0.15)
    setheading(0)
    pendown()
    right(90)
    width(width_nose)
    forward(radius * 0.35)
    width(1)


def draw_arc(
        radius_arc: float,
        x: float,
        y: float, width_arc: int = 8,
        color_arc: str = 'red',
        steps: int = 60
):
    """Рисует гладкую полуокружность (дугу на 180 градусов) по часовой стрелке."""
    penup()
    goto(x, y)
    setheading(-90)  # Смотрим строго вниз

    width(width_arc)
    pencolor(color_arc)
    pendown()

    # Длина половины окружности = pi * radius_arc
    step_length = (math.pi * radius_arc) / steps
    angle = 180 / steps

    for _ in range(steps):
        right(angle / 2)
        forward(step_length)
        right(angle / 2)

    # Возвращаем стандартную толщину и цвет пера для следующих фигур
    width(1)
    pencolor('black')


def draw_smile(

):
    r = 50
    arc_r = r * 0.65

    draw_circle(r, 0, 0, 'yellow')

    draw_circle(r * 0.15, -r * 0.35, r * 0.45, 'blue')
    draw_circle(r * 0.15, r * 0.35, r * 0.45, 'blue')
    draw_nose(r, 9)
    draw_arc(arc_r, arc_r, -r * 0.15, width_arc=8, color_arc='red')


def main():
    screensize(5000, 5000)
    shape('turtle')
    tracer(0)

    draw_smile() # основная функция

    penup()
    goto(500, 500)


    update()
    done()


if __name__ == '__main__':
    main()
