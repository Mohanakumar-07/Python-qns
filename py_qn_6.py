keys=["abc","def","ghi","jkl","mno","pqrs","tuv","wxyz"]
d={" ":("0",1)}
for i in range(len(keys)):
    for j in range(len(keys[i])):
        d[keys[i][j]]=(str(i+2),j+1)

msg=input()
presses=[]
total=0
prevkey=None
for ch in msg:
    k,c=d[ch]
    presses.append(k*c)
    total+=c
    if prevkey==k:
        total+=2
    prevkey=k

print(" ".join(presses))
print(total)
