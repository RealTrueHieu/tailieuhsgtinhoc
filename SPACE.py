s = input()
for i in range(len(s)):
    if s[i] == " ":
        print(i, end = " ")
        break
for h in range(len(s)-1,-1,-1):
    if s[h] == " ":
        print(h)
        break