def olma(a:str):
  dct={} 
  for i in a:
    if i not in dct:
        dct[i]=1
    else:
        dct[i]+=1    
  return dct


# b=input(">>>")
# natija=olma(b)
# print(natija)

def ozgargan_son(k,n):
   k=str(k)
   n=str(n)
   return k+n

# km=input(">>>")
# nm=input(">>>")

# natija=ozgargan_son(km,nm)
# print(natija)

def strs(a:str):
   for i in a:
      b=i[0]
      i[0]=i[len(i)-1]
      i[len(i)-1]=i[0]
   return a

# b=input(">>.")
# natija=strs(b)
# print(natija)  


def yyi(a:dict[int],b:dict[int]):
    for index,qimat in a.items:
       if index not in b:
          b[index]=qimat
       else:
          b[index]+=qimat  
    return b
d1={'a':100,'b':200,'c':300}
d2={'a':300,'b':200,'d':400}
new=yyi(d1,d2)
print(new)


