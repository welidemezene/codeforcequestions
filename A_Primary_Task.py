# Read number of integers
t = int(input())

for _ in range(t):
    a = input().strip()  # Read number as string

    # Check if it starts with "10" and has some digits after it
    if a.startswith("10") and len(a) > 2:
        remaining = a[2:]
        # Ensure no leading zero and integer >= 2
        if remaining[0] != '0' and int(remaining) >= 2:
            print("YES")
        else:
            print("NO")
    else:
        print("NO")
