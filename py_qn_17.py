n=int(input())
topper=None
tbest=-1

for _ in range(n):
    p=input().split()
    name=p[0]
    marks=list(map(int,p[1:6]))
    fails=[i for i in range(5) if marks[i]<35]

    if len(fails)==0:
        t=sum(marks)
        print(f"{name}: Total {t}, PASS")
        if t>tbest:
            tbest=t
            topper=name
    elif len(fails)==1 and marks[fails[0]]>=30:
        marks[fails[0]]=35
        t=sum(marks)
        print(f"{name}: Total {t}, PASS (Grace)")
        if t>tbest:
            tbest=t
            topper=name
    else:
        t=sum(marks)
        print(f"{name}: Total {t}, FAIL")

print("Topper:",topper if topper else "none")
