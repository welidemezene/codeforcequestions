t = int(input())
for _ in range(t):
    n = int(input())
    m = list(map(int, input().split()))
    occupied = set()
    valid = True
    for i , seat in enumerate(m):
        if i == 0:
            occupied.add(seat)
            continue
        is_occupied = False
            
        if i - 1 in occupied:
            is_occupied = True
            occupied.add(seat)
        if i + 1 in occupied:
            is_occupied = True
            occupied.add(seat)
        if not is_occupied:
            valid = False
            break      
    
    occupied.add(seat)

    if valid:
        print("YES")
    else:
        print("NO")        




