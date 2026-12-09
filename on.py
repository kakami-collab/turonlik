import json

# with open("oquvchilaar.json") as ptr:
#     data=json.load(ptr)
#     for filial in data["branches"]:
#         print(filial["name"])
#     print("__________2___________")
#     for filial in data["branches"]:
#         for odam in filial["students"]:

#             if odam['course']=="Python":
#                  print(odam['name'])
#     print("__________3__________")  
#     for flilial in data['branches']:
#         print(flilial['name'], len(flilial['students']))
#     print("__________4____________")
#     for fii in data['branches']:
#         for kishi in fii["students"]:
#             pass
        
# txt=' ali VALIYEV , malika jamolova,, SARDOR sobirov '
# txt.strip().split(",")
# print(txt.title())

# text = "Bahor keldi. Bahor go'zal, bahor yoqimli! Qish ketdi."
# dct={}
# for i in text.lower().split(" "):
#     if i not in dct:
#         dct[i]=1
#     else:
#         dct[i] +=1  
#         a=sorted(dct, key=dct.get)[-1]
# print(a, dct[a])


# lst = ['Python', 'java', 'python', 'C', 'JAVA', 'c++', 'C']
# lst1=[]
# for i in lst:
#     if :

# lst = [3, 1, 3, 2, 1, 5, 3]
# lst1=[]
# for i in lst:
#     if i not in lst1:
#         lst1.append(i)
# print(lst1)
lst=[]
with open("tete.json") as ptr:
    data=json.load(ptr)
    
    for i in data:
        if i["salary"]>=1000 and i["is_active"]==1 and i["role"]=='developer':
            lst.append(i["full_name"])
        

