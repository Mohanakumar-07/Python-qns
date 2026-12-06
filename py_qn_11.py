n,b=map(int,input().split())
x=list(map(int,input().split()))
p=0
d={0:[0]}
cnt=0
longest=0

for j in range(1,n+1):
    p+=x[j-1]
    t=p-b
    if t in d:
        cnt+=len(d[t])
        longest=max(longest,j-min(d[t]))
    d.setdefault(p,[]).append(j)

if cnt==0:
    print("NO STREAK")
else:
    print(cnt,longest)
