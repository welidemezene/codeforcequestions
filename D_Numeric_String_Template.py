t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    m = int(input())
    for _ in range(m):
        s = input().strip()
        if len(s) != n:
            print("NO")
            continue

        num_to_char = {}
        char_to_num = {}
        valid = True

        for i in range(n):
            num = a[i]
            ch = s[i]
            if num in num_to_char and num_to_char[num] != ch:
                valid = False
                break
            if ch in char_to_num and char_to_num[ch] != num:
                valid = False
                break
            num_to_char[num] = ch
            char_to_num[ch] = num

        print("YES" if valid else "NO")
