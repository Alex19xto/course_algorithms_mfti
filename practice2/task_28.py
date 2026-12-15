#!/usr/bin/python3

from pyrob.api import *


@task
def task_7_6():

    cnt_fill_walls = cell_is_filled()
    while cnt_fill_walls < 5:
        move_right()
        cnt_fill_walls += cell_is_filled()

if __name__ == '__main__':
    run_tasks()

    ## Корявое решение с лишним if внутри и break, вместо выноса это в условие цикла while
    # cnt = 0
    # while True:
    #     if cell_is_filled():
    #         cnt += 1
    #     if cnt == 5:
    #         break
    #     move_right()