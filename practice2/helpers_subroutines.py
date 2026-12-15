
from pyrob.api import *


def draw_fill_walls(vector: str):
    size = 3
    for _ in range(size-1):
        fill_cell()
        if vector == 'down':
            move_down()
        elif vector == 'left':
            move_left()
        else:
            raise RuntimeError('Не предусмотренный в условиях случай')
    fill_cell()

def create_fill_cross():
    move_right()
    draw_fill_walls('down')
    move_right()
    move_up()
    draw_fill_walls('left')
    move_up()