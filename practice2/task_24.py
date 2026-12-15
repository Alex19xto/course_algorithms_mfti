#!/usr/bin/python3

from pyrob.api import *
from helpers_subroutines import create_fill_cross


@task
def task_2_1():
    move_right()
    move_down()
    create_fill_cross()

if __name__ == '__main__':
    run_tasks()
