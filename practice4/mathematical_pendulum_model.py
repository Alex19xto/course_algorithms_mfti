from practice3 import graphics as gr
import math


SIZE_X = 400
SIZE_Y = 400

window = gr.GraphWin("Model_pendulum", SIZE_X, SIZE_Y)

# Длина нити(гипотенуза)
L = 100
# Угол отклонения нити от вертикали (в радианах)
phi = 1.2
# Угловая скорость
omega = 0.0
# Угловое ускорение
epsilon = 0.0
# Ускорение свободного падения (подобрано под шаг 1 кадр без dt)
g = 0.5

def draw_pivot():
    pivot = gr.Point(200, 200)
    pivot.setFill('red')
    pivot.draw(window)
    return pivot

def draw_canvas():

    rectangle = gr.Rectangle(gr.Point(0, 0), gr.Point(SIZE_X, SIZE_Y))
    rectangle.setFill('green')
    rectangle.draw(window)

def draw_ball(coords):

    circle = gr.Circle(coords, 10)
    circle.setFill('red')
    circle.draw(window)
    return circle

def update_epsilon(angle, g, len_thread):
    return -(g / len_thread) * math.sin(angle)


def update_omega(omega, epsilon):
    return omega + epsilon


def update_angle(angle, omega):
    return angle + omega

def get_ball_coords(coords_pivot, len_thread, angle_deviation):
    x = coords_pivot.x + len_thread * math.sin(angle_deviation)
    y = coords_pivot.y + len_thread * math.cos(angle_deviation)
    return gr.Point(x, y)

draw_canvas()
pivot = draw_pivot()
ball = draw_ball(get_ball_coords(pivot, L, phi))
coords = ball.getCenter()

line = gr.Line(pivot, coords)
line.draw(window)

while True:
    epsilon = update_epsilon(phi, g, L)
    omega = update_omega(omega, epsilon)
    phi = update_angle(phi, omega)

    new_coords = get_ball_coords(pivot, L, phi)
    ball.move(new_coords.x - coords.x, new_coords.y - coords.y)

    line.undraw()
    line = gr.Line(pivot, new_coords)
    line.draw(window)

    coords = new_coords

    gr.time.sleep(0.02)
