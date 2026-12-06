from turtle import *

screensize(5000, 5000)
speed(0)
shape('turtle')

n = 80 # кол-во углов, сторон
for _ in range(n):
    forward(3)
    left(360/n) # на сколько градусов один поворот



done()