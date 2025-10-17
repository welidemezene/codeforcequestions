t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
    
    if n == 1:
        print("NO")
        continue
    
    total = sum(arr)
    count_ones = arr.count(1)
    
    # The condition: total >= n + count_ones
    if total >= n + count_ones:
        print("YES")
    else:
        print("NO")