n=int(input())
x=list(map(int,input().split()))
s=sum(x)

if s%n!=0:
    print(-1)
else:
    avg=s//n
    m=0
    b=0
    for i in x:
        b+=i-avg
        m+=abs(b)
    print(m)
