#!/usr/bin/python3

from pyrob.api import *


@task
def task_8_22():
    # универсальное решение дял любой буквы Г с идеей идем туда где свободно и
    # добавляем отслеживание предыдущей клетки, чтобы не возвращаться назад
    back_cell = ''

    while True:
        if not wall_is_above() and back_cell != 'up':
            move_up()
            back_cell = 'down'
        elif not wall_is_beneath() and back_cell != 'down':
            move_down()
            back_cell = 'up'
        elif not wall_is_on_the_right() and back_cell != 'right':
            move_right()
            back_cell = 'left'
        elif not wall_is_on_the_left() and back_cell != 'left':
            move_left()
            back_cell = 'right'
        else:
            break


if __name__ == '__main__':
    run_tasks()
    # это должны быть именно if а не elif так как нету приоритета операции, невозможно угадать что какое-то дейтсвие важнее другого всегда будет
    # хотя нет у нас прост оне бывает ситуации когда мы например можем пойти вниз не впершись в стену по горизонтали значит через алиф будет работать и это важный фактор для завершения цикла

    ## простое решение для вертикальной буквы Г с единственным первым ходом только вверх
    # while not wall_is_above():
    #     move_up()
    #
    # if not wall_is_on_the_right():
    #     while not wall_is_on_the_right(): move_right()
    # else:
    #     while not wall_is_on_the_left(): move_left()