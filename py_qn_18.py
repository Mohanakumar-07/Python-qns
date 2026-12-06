n=int(input())
inside={}
total=0

for _ in range(n):
    p=input().split()
    act=p[0]
    car=p[1]
    time=p[2]
    h,m=map(int,time.split(":"))
    mins=h*60+m

    if act=="IN":
        if car in inside:
            print(car,"ALREADY INSIDE")
        else:
            inside[car]=mins
    else:
        if car not in inside:
            print(car,"NOT FOUND")
        else:
            dur=mins-inside[car]
            if dur<=60:
                fee=20
            else:
                fee=20+10*((dur-60+59)//60)
            total+=fee
            print(f"{car} paid {fee} for {dur} min")
            del inside[car]

print("Still inside:",len(inside))
print("Collected:",total)
