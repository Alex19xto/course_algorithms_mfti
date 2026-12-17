
x_start, y_start, x_end, y_end = (int(input()) for _ in range(4))

delta_x = abs(x_start-x_end)
delta_y = abs(y_start-y_end)

if delta_x == 0 or delta_y == 0 or delta_x == delta_y:
    print('YES')
else:
    print('NO')

    