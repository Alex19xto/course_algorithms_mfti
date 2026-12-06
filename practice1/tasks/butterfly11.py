from turtle import *


def draw_circle(step_length: int, steps: int = 120, clockwise: bool = False):
    """Рисует окружность (правильный многоугольник) из текущей точки."""
    turn = right if clockwise else left
    angle = 360 / steps
    for _ in range(steps):
        forward(step_length)
        turn(angle)


def draw_butterfly(count_wings: int = 5, step_length: int = 1, step_increment: float = 1):
    """Рисует бабочку из пар симметричных окружностей растущего радиуса."""

    left(90)
    for i in range(count_wings):
        draw_circle(step_length, 100, clockwise=False)
        draw_circle(step_length, 100, clockwise=True)
        step_length += step_increment


def main():
    screensize(5000, 5000)
    shape('turtle')
    tracer(0)

    draw_butterfly(count_wings=10, step_length=2, step_increment=0.7)

    update()
    done()


if __name__ == '__main__':
    main()


