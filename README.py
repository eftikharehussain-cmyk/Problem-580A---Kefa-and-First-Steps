# Problem-580A---Kefa-and-First-Steps
n = int(input())
lst = [x for x in map(int, input().split())]
cnt = 0
cnt1 = 0
for i in range(n-1):
    if lst[i] <= lst[i+1]:
        cnt += 1
        if cnt > cnt1:
            cnt1 = cnt
    else:
        cnt = 0
print(cnt1+1)
