n=int(input())
x=list(map(int,input().split()))
ml=1
ms=0
cl=1
cs=0

for i in range(1,n):
    if x[i]>x[i-1]:
        cl+=1
    else:
        cl=1
        cs=i
    if cl>ml:
        ml=cl
        ms=cs

print(ml,ms+1)
