#!/usr/bin/python3

from pyrob.api import *


@task
def task_7_5():
    move_right()

    passed = -1 # сколько клеток уже прошли после предыдущей закраски (быстрая шестерёнка)
    step = 0 # сколько клеток нужно пройти до следующей закраски (медленная шестерёнка)

    while not wall_is_on_the_right():
        passed += 1
        if passed == step:
            fill_cell()
            step += 1
            passed = 0

        move_right()


if __name__ == '__main__':
    run_tasks()

    ## Через вложенный цикл решение
    #
    # step = 0
    # move_right()
    # while not wall_is_on_the_right():
    #     for _ in range(step):
    #         if wall_is_on_the_right():
    #             break
    #         move_right()
    #     else:
    #         step += 1
    #         fill_cell()

