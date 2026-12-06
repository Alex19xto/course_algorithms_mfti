from turtle import *
import math

def draw_circle(
        radius: float = 150
):
    """Рисует окружность (правильный многоугольник)"""
    center = pos()
    color('red')
    penup()
    setheading(0)
    right(90)
    forward(radius)
    left(90)
    pendown()

    steps = 100
    angle = 360 / steps
    step_length = 2 * math.pi * radius / steps
    for _ in range(steps):
        forward(step_length)
        left(angle)

    color('black')
    penup()
    goto(*center)
    pendown()

def draw_star(
        vertices: int = 5,
        lengh_side_star: float = 100,
        with_circle: bool = False
):
    """Рисует звезду с нечетным количеством вершин и описывает окружностью по желанию """
    center = pos()

    if vertices % 2 != 0: # четность вершин влияет на расчет угла поворота
        rotation_angle = 180 - 180 / vertices
    else:
        rotation_angle = 180 - 360 / vertices

    radius = lengh_side_star / (2 * math.sin(math.radians(rotation_angle / 2)))  # вычисляю радиус через хорду и центральный угол(забей как там целая геометрия рисования треуголинка прямого и тд)

    if with_circle:
        draw_circle(radius)

    half_tip_angle = (180 - rotation_angle) / 2 # половина внутреннего угла звезды
    penup()
    setheading(0)
    left(half_tip_angle)
    forward(radius)
    left(180 - half_tip_angle)
    pendown()

    for _ in range(vertices):
        forward(lengh_side_star)
        left(rotation_angle)

    penup()
    goto(*center)
    setheading(0)
    pendown()

def main():
    screensize(5000, 5000)
    shape('turtle')
    tracer(0)

    draw_star(vertices=8, lengh_side_star=200, with_circle=True)
    penup()

    forward(300)
    pendown()
    draw_star(vertices=11, with_circle=True)


    update()
    done()

if __name__ == '__main__':
    main()

'''
Залить всю первую лабу на гит 
'''