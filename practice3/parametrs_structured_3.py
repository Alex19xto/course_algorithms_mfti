import graphics as gr
import math

def create_sky(
        weight: int | float,
        height: int | float,
        color: str = 'blue'
):
    sky = gr.Rectangle(gr.Point(0, 0), gr.Point(weight, height))
    sky.setFill(color)
    sky.setOutline(color)
    sky.draw(win)
    return height


def create_earth(
        y_point_start: int | float,
        color: str = 'gray'
):
    earth = gr.Rectangle(gr.Point(0, y_point_start + 1), gr.Point(width_win, height_win))
    earth.setFill(color)
    earth.draw(win)


def create_ray_sun(
        x: int | float,
        y: int | float,
        radius: int | float,
        angle: float,
        color: str
):
    r_in = radius * 1.1
    r_out = radius * 1.5
    half_width = 0.1

    p1 = gr.Point(
        x + r_in * math.cos(angle - half_width),
        y + r_in * math.sin(angle - half_width)
    )
    p2 = gr.Point(
        x + r_in * math.cos(angle + half_width),
        y + r_in * math.sin(angle + half_width)
    )
    p3 = gr.Point(
        x + r_out * math.cos(angle),
        y + r_out * math.sin(angle)
    )

    ray_sun = gr.Polygon([p1, p2, p3])
    ray_sun.setFill(color)
    ray_sun.draw(win)

def create_sun(
        x: int,
        y: int,
        radius: int | float,
        color: str = 'yellow'
):
    sun = gr.Circle(gr.Point(x, y), radius)
    sun.setFill(color)
    sun.draw(win)

    rays_count = 6
    start_angle = math.pi / 2
    end_angle = math.pi
    step = (end_angle - start_angle) / (rays_count - 1)

    for i in range(rays_count):
        angle = start_angle + i * step
        create_ray_sun(x, y, radius, angle, color)


def create_green_treangle(
    x: int,
    y: int,
    color: str
):
    half_width = 63  # половина ширины основания (211 - 85) / 2
    height = 70  # высота треугольника

    p1 = gr.Point(x - half_width, y)
    p2 = gr.Point(x + half_width, y)
    p3 = gr.Point(x, y - height)

    treangle = gr.Polygon([p1, p2, p3])
    treangle.setFill(color)
    treangle.setWidth(3)
    treangle.draw(win)

def create_crown(
    x: int,
    y: int,
    color: str
):
    step_y = 57  # на сколько пикселей поднимается каждый следующий ярус

    for i in range(3):
        create_green_treangle(x, y - i * step_y, color)

def create_trunk(
    x:int,
    y:int,
    color:str='brown'
):
    width = 16
    height = 60
    spruce_trunk = gr.Rectangle(gr.Point(x-width, y-height), gr.Point(x, y))
    spruce_trunk.setFill(color)
    spruce_trunk.setWidth(3)
    spruce_trunk.draw(win)

    return x - width // 2, y - height

def create_spruce(
    x:int,
    y:int
):
    crown_x, crown_y = create_trunk(x, y, 'brown')
    create_crown(crown_x, crown_y, 'green')

def create_body_house(
    x:int,
    y:int,
    color:str
):
    width = 220
    height = 230

    body_house = gr.Rectangle(gr.Point(x-width, y-height), gr.Point(x, y))
    body_house.setFill(color)
    body_house.setWidth(5)
    body_house.draw(win)
    return x - width // 2, y - height

def create_roof_house(
    x: int,
    y: int,
    color: str
):
    half_width = 110  # половина ширины основания
    height = 90  # высота треугольника

    p1 = gr.Point(x - half_width, y)
    p2 = gr.Point(x + half_width, y)
    p3 = gr.Point(x, y - height)

    treangle = gr.Polygon([p1, p2, p3])
    treangle.setFill(color)
    treangle.setWidth(5)
    treangle.draw(win)

def create_window_house(
    x: int,
    y: int,
    color: str
):
    half_width = 45  # половина ширины окна (90 / 2)
    height = 96  # высота окна
    top_offset = 65 # отступ вниз от верхнего края стен (подберите под ваш дом)

    top_y = y + top_offset
    bottom_y = top_y + height
    mid_y = top_y + height // 2

    # Рама окна
    window_house = gr.Rectangle(
        gr.Point(x - half_width, top_y),
        gr.Point(x + half_width, bottom_y)
    )
    window_house.setFill(color)
    window_house.setWidth(4)

    # Перекладины (вертикальная по центру x, горизонтальная по центру mid_y)
    window_grille_vertical = gr.Line(
        gr.Point(x, top_y),
        gr.Point(x, bottom_y)
    )
    window_grille_horizontal = gr.Line(
        gr.Point(x - half_width, mid_y),
        gr.Point(x + half_width, mid_y)
    )
    window_grille_vertical.setWidth(4)
    window_grille_horizontal.setWidth(4)

    window_house.draw(win)
    window_grille_vertical.draw(win)
    window_grille_horizontal.draw(win)

def create_house(
    x:int,
    y:int,
    color_body:str='gray',
    color_roof:str='red'
):
    center_body_x, upper_limit_body = create_body_house(x, y, color_body)
    create_roof_house(center_body_x, upper_limit_body, color_roof)
    create_window_house(center_body_x, upper_limit_body, gr.color_rgb(255, 200, 50))


def create_circle_for_cloud(
    x: int,
    y: int,
    radius: int | float,
    color: str
):

    white_circle_1 = gr.Circle(gr.Point(x, y), radius)
    white_circle_1.setFill(color)
    white_circle_1.draw(win)

def create_cloud(
    x: int,
    y: int,
    color: str = 'white',
):
    r = 38
    # Коэффициенты смещения (dx, dy) для каждого из 5 кругов
    offsets = [
        (-0.3, -0.45),  # 1. верхний левый
        (0.35, -0.45),  # 2. верхний правый
        (-0.65, 0),  # 3. нижний левый
        (0, 0),  # 4. нижний центральный
        (0.65, 0),  # 5. нижний правый
    ]

    for dx, dy in offsets:
        create_circle_for_cloud(x + r * dx, y + r * dy, r, color)

def draw_scenery():
    height_sky = create_sky(width_win, 290)
    create_earth(height_sky, gr.color_rgb(220, 220, 220))
    create_sun(870, 35, 130)
    create_house(650, 500,'gray', gr.color_rgb(128, 0, 32))

    # Создаем облака
    for i in range(4):
        if i % 2 == 0:
            color_cloud = 'gray'
            cloud_y = 80
        else:
            color_cloud = 'white'
            cloud_y = 150

        cloud_x = 115 + i * 165
        create_cloud(cloud_x, cloud_y, color_cloud)

    create_spruce(140, 430)

    # Создаём лес из 8 ёлочек слева от дома
    for i in range(8):
        spruce_x = 80 + (i * 135) % 315
        spruce_y = 415 + i * 24
        create_spruce(spruce_x, spruce_y)

    # Создаём лес из 4 ёлочек справа от дома
    for i in range(4):
        spruce_x = 735 + (i * 75) % 125
        spruce_y = 430 + i * 45
        create_spruce(spruce_x, spruce_y)

if __name__ == '__main__':
    width_win, height_win = 900, 600
    win = gr.GraphWin("Scenery", width_win, height_win)

    draw_scenery()

    win.getMouse()
    win.close()

