s=input()
req=len(set(s))
cnt={}
have=0
bl=len(s)+1
bs=0
l=0

for r in range(len(s)):
    c=s[r]
    cnt[c]=cnt.get(c,0)+1
    if cnt[c]==1:
        have+=1
    while have==req:
        if r-l+1<bl:
            bl=r-l+1
            bs=l
        cnt[s[l]]-=1
        if cnt[s[l]]==0:
            have-=1
        l+=1

print(bl,bs+1)
print(s[bs:bs+bl])
