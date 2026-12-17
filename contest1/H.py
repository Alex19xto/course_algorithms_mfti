num = int(input())
cnt = 0
while num != 0:
    cnt += not num % 2
    num = int(input())
print(cnt)