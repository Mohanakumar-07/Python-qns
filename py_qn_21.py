r,s=map(int,input().split())
n=int(input())
rows=[['.' for _ in range(s)] for _ in range(r)]

for _ in range(n):
    p=input().split()
    if p[0]=="BOOK":
        row=p[1]
        seat=int(p[2])
        cnt=int(p[3])
        ri=ord(row)-ord('A')
        start=seat-1
        end=start+cnt-1
        if start<0 or end>=s or any(rows[ri][i]!='.' for i in range(start,end+1)):
            print("FAILED")
        else:
            for i in range(start,end+1):
                rows[ri][i]='X'
            print(f"BOOKED {row}{seat} to {row}{end+1}")
    else:
        cnt=int(p[1])
        found=False
        for ri in range(r):
            row=rows[ri]
            run=0
            for i in range(s):
                if row[i]=='.':
                    run+=1
                    if run==cnt:
                        start=i-cnt+1
                        for k in range(start,i+1):
                            row[k]='X'
                        rowname=chr(ord('A')+ri)
                        print(f"BEST {rowname}{start+1} to {rowname}{i+1}")
                        found=True
                        break
                else:
                    run=0
            if found:
                break
        if not found:
            print("HOUSEFULL")

for ri in range(r):
    print(chr(ord('A')+ri),"".join(rows[ri]))
