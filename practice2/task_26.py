#!/usr/bin/python3

from pyrob.api import *
from helpers_subroutines import create_fill_cross

def create_row_cross(size:int=10):
    create_fill_cross()
    for _ in range(size-1):
        move_right(4)
        create_fill_cross()
    move_left(4 * (size - 1))


@task(delay=0.02)
def task_2_4():
     create_row_cross()
     for _ in range(4):
        move_down(4)
        create_row_cross()


if __name__ == '__main__':
    run_tasks()
