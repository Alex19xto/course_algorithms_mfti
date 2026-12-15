#!/usr/bin/python3

from pyrob.api import *


def get_field_size():
    """Измеряет сторону квадратного поля и возвращает робота в исходный угол."""
    len_side = 1
    while not wall_is_beneath():
        len_side += 1
        move_down()
    move_up(len_side - 1)
    return len_side


@task(delay=0.05)
def task_9_3():
    side = get_field_size()

    for y in range(side):
        for x in range(side):
            if (x != y) and (x+y != side-1):
                fill_cell()
            if not wall_is_on_the_right():
                move_right()
        move_left(side - 1)
        if not wall_is_beneath():
            move_down()


if __name__ == '__main__':
    run_tasks()
    ## Есть второе решение, у студента мфти оно было
    ## Он там заменяет мое возвращение влевую сторону каждый раз
    ## На отслеживание через флаг четности Y и когда четный вправо двигается, когда не четный влево
    ## с точки зрения скорости и не делания лишней работы оно лучше, просто мое решение чуть попроще прочитать и понять