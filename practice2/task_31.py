#!/usr/bin/python3

from pyrob.api import *



@task(delay=0.1)
def task_8_30():

    while True:

        while not wall_is_on_the_right() and wall_is_beneath():
            move_right()

        while not wall_is_on_the_left() and wall_is_beneath():
            move_left()

        if wall_is_beneath():
            break

        move_down()




if __name__ == '__main__':
    run_tasks()


    ### Еще более легко читаемое решение, но лишний цикл для хода в низ которого монжо избежать
    #
    # # спускаемся, пока под нами нет стены
    # while not wall_is_beneath():
    #     move_down()
    #
    # # если слева не нашли, идём вправо
    # while wall_is_beneath() and not wall_is_on_the_right():
    #     move_right()
    #
    # # ищем проём влево (останавливаемся, как только под нами нет стены)
    # while wall_is_beneath() and not wall_is_on_the_left():
    #     move_left()
    #
    # # прошли весь уровень, а стена под нами всё ещё есть, значит это дно
    # if wall_is_beneath():
    #     break
