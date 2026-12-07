ptr=open("moshina.txt","r")
data=ptr.read().split("\n")
dct={}
for i in data[1::]:
    c=i.split(",")
    if c[-1] not in dct:
        dct[c[4]]=1
    else:
        dct[c[4]]+=1
# print(dct)   

# print(a) 
max_brend=max(dct,key=dct.get)
print(f"eng kop brend {max_brend}")
print("mashinalar soni: ",dct[max_brend])  

davlat={}
for i in data:
    c=i.split(",")
    if c[4]==max_brend:
        # davlat=c[-1]
        if c[-1] in davlat:
            davlat[c[-1]]+=1
        else:
            davlat[c[-1]]=1
max_davlat=max(davlat,key=davlat.get)
min_davlat=min(davlat.values())                
print("Eng ko'p davlat:", max_davlat, davlat[max_davlat])


print("Eng kam davlatlar:")
for country, count in davlat.items():
    if count == min_davlat:
        print(country, count)

#
