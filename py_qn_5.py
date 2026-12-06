balls=input().split()
over=1
legal=0
runs=0
total=0
wkts=0

for b in balls:
    if b=="Wd" or b=="Nb":
        runs+=1
        total+=1
    elif b=="W":
        legal+=1
        wkts+=1
    else:
        v=int(b)
        legal+=1
        runs+=v
        total+=v

    if legal==6:
        print(f"Over {over}: {runs} runs, Score {total}/{wkts}")
        over+=1
        legal=0
        runs=0

if legal>0:
    print(f"Over {over} ({legal} balls): {runs} runs, Score {total}/{wkts}")
