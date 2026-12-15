#!/usr/bin/python3

from pyrob.api import *


@task
def task_8_29():
    previous_wall = ''
    while wall_is_above() and wall_is_beneath():
        if not wall_is_on_the_left() and previous_wall != 'left':
            move_left()
            previous_wall = 'right'
        else:
            if not wall_is_on_the_right():
                move_right()
                previous_wall = 'left'
            else:
                break
    else:
        while not wall_is_above():
            move_up()
        while not wall_is_on_the_left():
            move_left()



if __name__ == '__main__':
    run_tasks()
