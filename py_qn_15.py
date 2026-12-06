price={"T":10,"C":15,"S":12,"V":8,"P":20}
name={"T":"Tea","C":"Coffee","S":"Samosa","V":"Vada","P":"Puff"}
order=["T","C","S","V","P"]
codes=input().split()
qty={"T":0,"C":0,"S":0,"V":0,"P":0}
inv=0
tot=0

for c in codes:
    u=c.upper()
    if u in price:
        qty[u]+=1
        tot+=price[u]
    else:
        inv+=1

for o in order:
    if qty[o]>0:
        print(name[o],"x",qty[o],"=",qty[o]*price[o])

print("Invalid codes:",inv)
print("Total:",tot)
