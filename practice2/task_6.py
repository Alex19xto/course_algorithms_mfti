#!/usr/bin/python3

from pyrob.api import *


@task
def task_5_3():
    """
    Решение через конечный автомат.
    Мы замкнули флаговую переменную в момент когда стена оказалась под нами
    и больше она в прежнее состояние не вернется - это и есть простейший автомат.
    """
    was_wall = wall_is_beneath()

    while not was_wall or wall_is_beneath():
        move_right()
        was_wall = was_wall or wall_is_beneath() # конечный автомат на 2 состояния:


if __name__ == '__main__':
    run_tasks()
