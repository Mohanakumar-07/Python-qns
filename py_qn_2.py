s=input()
ml=0
ms=0
cl=0
cs=0
for i in range(len(s)):
    if s[i]=="0":
        if cl==0:
            cs=i
        cl+=1
        if cl>ml:
            ml=cl
            ms=cs
    else:
        cl=0

if ml==0:
    print("ALL LIT")
else:
    print(ml,ms+1)
