n=int(input())
tot=0
for _ in range(n):
    p=input().split()
    name=p[0]
    a=int(p[1])
    b=int(p[2])
    if b<a:
        print(name+": INVALID")
        continue
    d=b-a
    if d<=14:
        f=0
    elif d<=21:
        f=(d-14)*2
    else:
        f=14+(d-21)*5
    if f>100:
        f=100
    tot+=f
    print(f"{name}: {d} days, fine {f}")

print("Collected:",tot)
