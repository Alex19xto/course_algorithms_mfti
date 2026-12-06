from turtle import *



def draw_circle(step_length: int, steps: int=120, clockwise: bool = False):
    """Рисует окружность (правильный многоугольник) из текущей точки."""
    turn = right if clockwise else left
    angle = 360 / steps
    for _ in range(steps):
        forward(step_length)
        turn(angle)

def draw_flower(petals_pairs:int, step_length:int):
    """Рисует цветок из попарно противоположных лепестков."""

    turn_angle = 360 / (petals_pairs * 2) # угол поворота по количству пар лепестков(верхний лист делим на сколько кругов будет а нижний отзеркалится)

    for _ in range(petals_pairs):
        draw_circle(step_length,100, clockwise=False)
        draw_circle(step_length,100, clockwise=True)
        left(turn_angle)

if __name__ == '__main__':
    screensize(5000, 5000)
    shape('turtle')
    tracer(0)

    draw_flower(petals_pairs=3, step_length=5)

    update()
    done()

