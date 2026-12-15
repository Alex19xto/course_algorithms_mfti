#!/usr/bin/python3

from pyrob.api import *


@task
def task_7_7():

    cnt_fill_walls = cell_is_filled()
    while cnt_fill_walls < 3 and not wall_is_on_the_right():
        move_right()
        if cell_is_filled():
            cnt_fill_walls += 1
        else:
            cnt_fill_walls = 0




if __name__ == '__main__':
    run_tasks()

    ## Версия с накоплением и одновременной првоеркой пустая клетка или нет и если клетка пустая,
    ## то автоматом все накопления сбросятся в 0
    #
    # cnt_fill_walls = cell_is_filled()
    # while cnt_fill_walls < 3 and not wall_is_on_the_right():
    #     move_right()
    #     cnt_fill_walls = (cnt_fill_walls + 1) * cell_is_filled()
