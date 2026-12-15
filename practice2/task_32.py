#!/usr/bin/python3

from pyrob.api import *

def process_corridor():
    cnt = 0
    while not wall_is_above():
        move_up()

    while not wall_is_beneath():
        if cell_is_filled():
            cnt += 1
        else:
            fill_cell()
        move_down()
    return cnt

@task(delay=0.01)
def task_8_18():
    prefilled_count = 0

    while wall_is_beneath():

        if wall_is_above():
            fill_cell()
        else:
            prefilled_count += process_corridor()

        move_right()

    mov('ax', prefilled_count)

if __name__ == '__main__':
    run_tasks()
