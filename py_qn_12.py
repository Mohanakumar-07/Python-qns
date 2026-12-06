n=int(input())
songs=input().split()
last={}
start=0
bl=0
bs=0

for i in range(n):
    s=songs[i].lower()
    if s in last and last[s]>=start:
        start=last[s]+1
    last[s]=i
    if i-start+1>bl:
        bl=i-start+1
        bs=start

print(bl)
print(" ".join(songs[bs:bs+bl]))
