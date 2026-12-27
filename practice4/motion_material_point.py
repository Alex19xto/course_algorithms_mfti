from practice3 import graphics as gr

SIZE_X = 800
SIZE_Y = 800

window = gr.GraphWin("Model", SIZE_X, SIZE_Y)
# Начальное положение шарика
coords = gr.Point(400, 700)

# Скорость(вектор)
velocity = gr.Point(2, 0)

# Ускорение
acceleration = gr.Point(0, 0)

def draw_ball(coords):
    """ Рисует окружность с радиусом 10 красного цвета"""

    circle = gr.Circle(coords, 10)
    circle.setFill('red')
    circle.draw(window)
    return  circle

def add(point1, point2):
    """
        Реализует сложение двух векторов.
        По смыслу складывается текущее положение шарика и вектор его скорости
        Возвращает новое положение шарика после перемещения в пространстве за единицу времени
    """

    new_point = gr.Point(point1.x + point2.x,
                         point1.y + point2.y)

    return new_point

def sub(point_1, point_2):
    new_point = gr.Point(point_1.x - point_2.x,
                         point_1.y - point_2.y)

    return new_point

def clear_window():
    """
        Перекрашивает весь холст зеленый, чтобы избавиться от предыдущего положения(кадра) шарика
        Добавляет солнце, как объект относительно которого высчитывается цетнральная сила тяжести
        для нашего шарика
    """
    rectangle = gr.Rectangle(gr.Point(0, 0), gr.Point(SIZE_X, SIZE_Y))
    rectangle.setFill('green')
    rectangle.draw(window)

    sun = gr.Circle(gr.Point(400, 400), 50)
    sun.setFill('yellow')
    sun.draw(window)
    return rectangle, sun

def check_coords(coords, velocity):
    """
        Если следующие координаты шарика выходят за границы поля,
        то вектор скорости меняет направление на противоположное,
    """

    if coords.x < 0 or coords.x > SIZE_X:
        velocity.x = -velocity.x

    if coords.y < 0 or coords.y > SIZE_Y:
        velocity.y = -velocity.y

def update_coords(coords, velocity):

    return add(coords, velocity)

def update_velocity(velocity, acceleration):

    return add(velocity, acceleration)


def update_acceleration(ball_coords, center_coords):
    """
        По формуле всемирного тяготения вычисляет вектор ускорения
        (куда и на сколько изменить скорость на этом шаге)
    """
    diff = sub(ball_coords, center_coords) # считает вектор(расстояние) от солнца до мяча
    distance_2 = (diff.x ** 2 + diff.y ** 2) ** (3/2)

    G = 2000

    return gr.Point(-diff.x*G/distance_2, -diff.y*G/distance_2)

background, sun = clear_window()
ball = draw_ball(coords)

while True:

    acceleration = update_acceleration(coords, sun.getCenter())

    new_coords = update_coords(coords, velocity)
    velocity = update_velocity(velocity, acceleration)
    check_coords(new_coords, velocity)


    ball.move(new_coords.x - coords.x, new_coords.y-coords.y)
    coords = new_coords

    gr.time.sleep(0.02)

