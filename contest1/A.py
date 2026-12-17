
num = int(input())

total = 0

while num > 0:
    total += num % 10

    num //= 10
print(total)



## Решение через map
#
# num = int(input())
# total = sum(map(int, str(num)))
# print(total)