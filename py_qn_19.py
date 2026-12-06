bal=int(input())
n=int(input())
done=0
blocked=0
spent=0

for i in range(n):
    a,b,h=map(int,input().split())
    fare=10+2*abs(b-a)
    if h in [8,9,10,17,18,19]:
        fare+=5
    if bal>=fare:
        bal-=fare
        done+=1
        spent+=fare
        print(f"Trip {i+1}: {fare} | Balance {bal}")
    else:
        blocked+=1
        print(f"Trip {i+1}: BLOCKED (need {fare}, have {bal})")

print(f"Done {done}, Blocked {blocked}, Spent {spent}")
