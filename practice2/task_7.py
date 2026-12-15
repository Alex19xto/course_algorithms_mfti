#!/usr/bin/python3

from pyrob.api import *


@task
def task_5_4():
    """
        Решение в один цикл с идеей, что есть 3 условия для конечной клетки и
        куда ходить можно через услвоия закостылить.(все из-за линейности дейсвтий, они вегда разные
        то влево, то вправо и тд.)

        Но есть через 3 цикла решение простое
    """
    was_on_wall = False  # обошли стену уже
    while not wall_is_above() or not wall_is_on_the_left() or not was_on_wall:
        if wall_is_on_the_left() and not wall_is_beneath():  # если слева стена а снизу свободно
            move_down()
        elif wall_is_beneath():  # если только снизу стена
            move_right()
        elif not wall_is_beneath() and not wall_is_above():  # если сверху и снизу свободно
            move_down()
            move_left()
            was_on_wall = True
        elif wall_is_above():
            move_left()
        else:
            raise RuntimeError('Не предусмотренный в условиях случай')

if __name__ == '__main__':
    run_tasks()
