# ptr=open("text.txt","r")
# data=ptr.read().split("\n")

# dct={}
# for nomi in data[1::]:
#     c=nomi.split(",")
#     if c[-1] not in dct:
#         dct[c[-1]]=1
#     else:
#         dct[c[-1]]+=1  
# print(dct)

# new=[]
# for karta_turi in data[1::]:
#     c=karta_turi.split(",")
#     if c[1].lower()=="visa":
#         new.append(karta_turi) 
# new.sort(key=lambda x: x.split(",")[-1])   
# print(new)       
# a=['1','2','3','4','5','6','7','8','9','0']
# for karta in data[1::]:
#     st=set()
#     c=karta.split(",")[0]
#     for i in c:
#         st.add(i)
#     if len(st)==len(a):
#         print(karta)    


# ptr.close()


# ptr=open("internet.txt","r")
# data=ptr.read().split("\n")

# ptr = open("sinf.txt", "r")

# data = ptr.read().split("\n")

# for qator in data:
#     bolak = qator.split(',')
#     for iktalik in bolak[-2].split("-"):
#         if iktalik.isdigit():
#             break
#     else:
#         print(bolak[-2])

# ptr.close()



# dc={}
# for davlat in data:
#     c=davlat.split(",")
#     if c[-1] not in dc:
#         dc[c[-1]]=1
#     else:
#         dc[c[-1]]+=1    
# print(dc)

# ptr.close()


# ptr=open("xato-malumot.txt","r")
# data=ptr.read().split("\n")
# # for malumot in data:
# #     c=malumot.split(",")
# #     b=c[2].split("-")
# #     if 2026-int(b[-1])>50:
# #         print(malumot)

# dct={}
# for i in data:
#     c=i.split(",")
#     b=c[2].split("-")
#     if 1950<int(b[-1])<2005:
#         if b[-1] not in dct:
#             dct[b[-1]]=1
#         else:
#             dct[b[-1]]+=1    

# print(dct)


# ptr.close()










