p=int(input())
n=int(input())
words=input().split()
seen=set()
lost=False
prev=None

for i in range(n):
    w=words[i]
    lw=w.lower()
    t=i+1
    pl=(t-1)%p+1
    if len(w)<3:
        print(f"Player {pl} loses at turn {t}: TOO SHORT")
        lost=True
        break
    if i>0 and lw[0]!=prev[-1]:
        print(f"Player {pl} loses at turn {t}: WRONG START")
        lost=True
        break
    if lw in seen:
        print(f"Player {pl} loses at turn {t}: REPEATED")
        lost=True
        break
    seen.add(lw)
    prev=lw

if not lost:
    best=words[0]
    for w in words:
        if len(w)>len(best):
            best=w
    print("No one lost. Longest word:",best)
