x=input()
d,m=x.split("/")
d=int(d)
m=int(m)
dm=[31,28,31,30,31,30,31,31,30,31,30,31]

if m<1 or m>12 or d<1 or d>dm[m-1]:
    print("Invalid Date")
else:
    doy=sum(dm[:m-1])+d
    names=["Thursday","Friday","Saturday","Sunday","Monday","Tuesday","Wednesday"]
    w=names[(doy-1)%7]
    status="Holiday" if w in ["Saturday","Sunday"] else "Working"
    print(w,"Day",doy,status)
