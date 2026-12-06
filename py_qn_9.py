n=int(input())
e=list(map(int,input().split()))
seen=set()
proxy=0

for x in e:
    if x<1 or x>n:
        proxy+=1
    elif x in seen:
        proxy+=1
    else:
        seen.add(x)

absent=[i for i in range(1,n+1) if i not in seen]
print("Absent:"," ".join(map(str,absent)) if absent else "none")
print("Proxy:",proxy)
