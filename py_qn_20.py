n=int(input())
acc={}

for _ in range(n):
    p=input().split()
    cmd=p[0]
    if cmd=="OPEN":
        name=p[1]
        amt=int(p[2])
        if name in acc or amt<500:
            print(name,"CANNOT OPEN")
        else:
            acc[name]=amt
            print(name,"OPENED",amt)
    elif cmd=="DEPOSIT":
        name=p[1]
        amt=int(p[2])
        if name not in acc:
            print(name,"NO ACCOUNT")
        else:
            acc[name]+=amt
            print(name,"BALANCE",acc[name])
    elif cmd=="WITHDRAW":
        name=p[1]
        amt=int(p[2])
        if name not in acc:
            print(name,"NO ACCOUNT")
        elif acc[name]-amt<500:
            print(name,"INSUFFICIENT")
        else:
            acc[name]-=amt
            print(name,"BALANCE",acc[name])
    else:
        a,b,amt=p[1],p[2],int(p[3])
        if a not in acc:
            print(a,"NO ACCOUNT")
        elif b not in acc:
            print(b,"NO ACCOUNT")
        elif acc[a]-amt<500:
            print(a,"INSUFFICIENT")
        else:
            acc[a]-=amt
            acc[b]+=amt
            print(a,"SENT",amt,"TO",b)

for name in sorted(acc):
    print(name,acc[name])
