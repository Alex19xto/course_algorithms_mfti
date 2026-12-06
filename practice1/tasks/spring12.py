from turtle import *


def draw_arc(step_length: float, steps: int = 60):
    """Рисует гладкую полуокружность (дугу на 180 градусов) по часовой стрелке."""

    angle = 180 / steps
    for _ in range(steps):
        right(angle / 2)
        forward(step_length)
        right(angle / 2)


def draw_spring(n: int, coil_size: float, ratio: float = 5.0):
    """Рисует пружину из n верхних дуг и (n - 1) нижних петель."""
    left(90)


    for i in range(n):
        draw_arc(coil_size)
        if i < n - 1:
            draw_arc(coil_size / ratio)

def main():
    screensize(5000, 5000)
    shape('turtle')
    tracer(0)

    draw_spring(11, 3, 3)

    update()
    done()


if __name__ == '__main__':
    main()
