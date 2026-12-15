#!/usr/bin/python3

from pyrob.api import *
from helpers_subroutines import create_fill_cross



@task
def task_2_2():
    move_down()
    create_fill_cross()
    for _ in range(4):
        move_right(4)
        create_fill_cross()

if __name__ == '__main__':
    run_tasks()
