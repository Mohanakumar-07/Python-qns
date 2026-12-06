def nextperm(s):
    a=list(s)
    i=len(a)-2
    while i>=0 and a[i]>=a[i+1]:
        i-=1
    if i<0:
        return None
    j=len(a)-1
    while a[j]<=a[i]:
        j-=1
    a[i],a[j]=a[j],a[i]
    a[i+1:]=reversed(a[i+1:])
    return "".join(a)

t=int(input())
for _ in range(t):
    s=input()
    r=nextperm(s)
    if r is None:
        print("NO UPGRADE")
    else:
        print(r,int(r)-int(s))
