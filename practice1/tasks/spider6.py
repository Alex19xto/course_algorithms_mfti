from turtle import *

screensize(5000, 5000)
tracer(0)
shape('turtle')


n = 12
right(45)
step = 150
for _ in range(n):
    forward(step)
    stamp()
    back(step)
    right(360 / n)



update()
done()