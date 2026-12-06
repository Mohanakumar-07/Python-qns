cap=int(input())
n=int(input())
w=list(map(int,input().split()))

t=0
c=0
for i in w:
    if t+i>cap:
        break
    t+=i
    c+=1

if c==n:
    print("ALL IN",t)
else:
    print(c,t,"WAITING",n-c)
