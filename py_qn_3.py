def ispal(x):
    for i in range(3):
        if x[i]!=x[5-i]:
            return False
    return True

t=int(input())
for _ in range(t):
    n=input()
    x=int(n)
    c=0
    while True:
        x=(x+1)%1000000
        c+=1
        s=str(x).zfill(6)
        if ispal(s):
            print(s,c)
            break
