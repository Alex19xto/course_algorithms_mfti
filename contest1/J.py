num = int(input())
mx = 0
cnt = 0
while num != 0:
    if num > mx:
        mx = num
        cnt = 1
    elif num == mx:
        cnt += 1
    elif num < mx:
        pass
    else:
        raise RuntimeError('Непредусмотренный случай!')
    num = int(input())
print(cnt)