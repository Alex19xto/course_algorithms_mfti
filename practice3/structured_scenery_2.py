import graphics as gr


def draw_sky():
    sky = gr.Rectangle(gr.Point(0, 0), gr.Point(900, 290))
    sky.setFill('blue')
    sky.setOutline('blue')
    sky.draw(win)

def draw_earth():
    earth = gr.Rectangle(gr.Point(0, 291), gr.Point(900, 600))
    earth.setFill(gr.color_rgb(220, 220, 220))
    earth.draw(win)

def draw_sun():
    sun = gr.Circle(gr.Point(870, 35), 130)
    sun.setFill('yellow')

    ray_sun_1 = gr.Polygon([gr.Point(726, 4), gr.Point(722, 34), gr.Point(674, 15)])
    ray_sun_1.setFill('yellow')

    ray_sun_2 = gr.Polygon([gr.Point(723, 52), gr.Point(731, 82), gr.Point(677, 81)])
    ray_sun_2.setFill('yellow')

    ray_sun_3 = gr.Polygon([gr.Point(738, 99), gr.Point(757, 123), gr.Point(707, 141)])
    ray_sun_3.setFill('yellow')

    ray_sun_4 = gr.Polygon([gr.Point(770, 137), gr.Point(796, 154), gr.Point(756, 189)])
    ray_sun_4.setFill('yellow')

    ray_sun_5 = gr.Polygon([gr.Point(812, 163), gr.Point(842, 173), gr.Point(818, 219)])
    ray_sun_5.setFill('yellow')

    ray_sun_6 = gr.Polygon([gr.Point(860, 178), gr.Point(890, 176), gr.Point(878, 227)])
    ray_sun_6.setFill('yellow')

    sun.draw(win)
    ray_sun_1.draw(win)
    ray_sun_2.draw(win)
    ray_sun_3.draw(win)
    ray_sun_4.draw(win)
    ray_sun_5.draw(win)
    ray_sun_6.draw(win)

def draw_spruce():
    spruce_trunk = gr.Rectangle(gr.Point(140, 430), gr.Point(156, 490))
    spruce_trunk.setFill('brown')
    spruce_trunk.setWidth(3)
    spruce_trunk.draw(win)

    spruce_crown_1 = gr.Polygon([gr.Point(85, 439), gr.Point(211, 439), gr.Point(148, 370)])
    spruce_crown_1.setFill('green')
    spruce_crown_1.setWidth(3)
    spruce_crown_1.draw(win)

    spruce_crown_2 = gr.Polygon([gr.Point(85, 385), gr.Point(211, 385), gr.Point(148, 310)])
    spruce_crown_2.setFill('green')
    spruce_crown_2.setWidth(3)
    spruce_crown_2.draw(win)

    spruce_crown_3 = gr.Polygon([gr.Point(85, 325), gr.Point(211, 325), gr.Point(148, 250)])
    spruce_crown_3.setFill('green')
    spruce_crown_3.setWidth(3)
    spruce_crown_3.draw(win)

def draw_cloud_1():
    white_circle_1 = gr.Circle(gr.Point(115, 80), 38)
    white_circle_1.setFill('white')
    white_circle_1.draw(win)

    white_circle_2 = gr.Circle(gr.Point(145, 80), 38)
    white_circle_2.setFill('white')
    white_circle_2.draw(win)

    white_circle_3 = gr.Circle(gr.Point(100, 100), 38)
    white_circle_3.setFill('white')
    white_circle_3.draw(win)

    white_circle_4 = gr.Circle(gr.Point(130, 100), 38)
    white_circle_4.setFill('white')
    white_circle_4.draw(win)

    white_circle_5 = gr.Circle(gr.Point(160, 100), 38)
    white_circle_5.setFill('white')
    white_circle_5.draw(win)

def draw_cloud_2():
    white_circle_1 = gr.Circle(gr.Point(290, 155), 38)
    white_circle_1.setFill('gray')
    white_circle_1.draw(win)

    white_circle_2 = gr.Circle(gr.Point(320, 155), 38)
    white_circle_2.setFill('gray')
    white_circle_2.draw(win)

    white_circle_3 = gr.Circle(gr.Point(275, 175), 38)
    white_circle_3.setFill('gray')
    white_circle_3.draw(win)

    white_circle_4 = gr.Circle(gr.Point(305, 175), 38)
    white_circle_4.setFill('gray')
    white_circle_4.draw(win)

    white_circle_5 = gr.Circle(gr.Point(335, 175), 38)
    white_circle_5.setFill('gray')
    white_circle_5.draw(win)

def draw_cloud_3():
    white_circle_1 = gr.Circle(gr.Point(470, 65), 38)
    white_circle_1.setFill('white')
    white_circle_1.draw(win)

    white_circle_2 = gr.Circle(gr.Point(500, 65), 38)
    white_circle_2.setFill('white')
    white_circle_2.draw(win)

    white_circle_3 = gr.Circle(gr.Point(455, 85), 38)
    white_circle_3.setFill('white')
    white_circle_3.draw(win)

    white_circle_4 = gr.Circle(gr.Point(485, 85), 38)
    white_circle_4.setFill('white')
    white_circle_4.draw(win)

    white_circle_5 = gr.Circle(gr.Point(515, 85), 38)
    white_circle_5.setFill('white')
    white_circle_5.draw(win)

def draw_house():
    body_house = gr.Rectangle(gr.Point(550, 230), gr.Point(770, 460))
    body_house.setFill('gray')
    body_house.setWidth(5)
    body_house.draw(win)

    window_house = gr.Rectangle(gr.Point(615, 297), gr.Point(705, 393))
    window_house.setFill(gr.color_rgb(255, 200, 50))
    window_house.setWidth(4)
    window_grille_vertical = gr.Line(gr.Point(660, 297), gr.Point(660, 393))
    window_grille_horizontal = gr.Line(gr.Point(615, 345), gr.Point(705, 345))
    window_grille_vertical.setWidth(4)
    window_grille_horizontal.setWidth(4)

    window_house.draw(win)
    window_grille_vertical.draw(win)
    window_grille_horizontal.draw(win)

    roof_house = gr.Polygon([gr.Point(550, 230), gr.Point(770, 230), gr.Point(660, 140)])
    roof_house.setWidth(5)
    roof_house.setFill(gr.color_rgb(128, 0, 32))
    roof_house.draw(win)

def draw_scenery():
    draw_sky()
    draw_sun()
    draw_cloud_1()
    draw_cloud_2()
    draw_cloud_3()
    draw_earth()
    draw_house()
    draw_spruce()


if __name__ == '__main__':

    win = gr.GraphWin("Scenery", 900, 600)

    draw_scenery()

    win.getMouse()
    win.close()
