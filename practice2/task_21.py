#!/usr/bin/python3

from pyrob.api import *


@task(delay=0.05)
def task_4_11():
    ln = 13

    for i in range(ln):
        if i % 2 == 0:
            for _ in range(ln - i):
                move_right()
                move_down()
                fill_cell()
            move_left()
        else:
            for _ in range(ln - i):
                fill_cell()
                move_up()
                move_left()
            move_down()
    move_down()
    move_right()

if __name__ == '__main__':
    run_tasks()
