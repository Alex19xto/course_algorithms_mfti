num = int(input())
mx = 0
while num != 0:
    mx = max(num, mx)
    num = int(input())
print(mx)