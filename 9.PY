import json
# with open("tat.json","w") as ptr:
#    lst=[
#       {     "nom":input(">>> "),
#             "narx": int(input(">>")),
#             "son":int(input(">>>"))},
#       {     "nom":input(">>> "),
#             "narx": int(input(">>")),
#             "son":int(input(">>>"))},
#       {     "nom":input(">>> "),
#             "narx": int(input(">>")),
#             "son":int(input(">>>"))}      
#    ]
#    json.dump(lst,ptr,indent=4)
# with open("tat.json") as ptr:
#    data=json.load(ptr)
#    som=0
#    for mahsulot in data:
#       som+=mahsulot["narx"]*mahsulot["son"]
# print(som)      
      
#   lst=[
#       {
#          "shahar":"toshken",
#          "aholi": 5000000
#       },
#        {
#           "shahar":"olmaliq",
#           "aholi": 1200000 
#       },
#        {
#           "shahar":"turon",
#           "aholi": 400000   
#       },
#        {
#           "shahar":"baxt",
#           "aholi": 230000   }  
#    ]  
#   json.dump(lst,ptr,indent=4)
# with open("tat.json") as ptr:
#    data=json.load(ptr)
#    max_aholi=max(data,key=lambda x: x["aholi"])
#    print(max_aholi["shahar"])

#  2-masala
# with open("tat.json") as ptr:
#     data=json.load(ptr)
    # for mahsulot in data:
    #     if 500<mahsulot["price"]<1000:
    #         print(mahsulot["id"] , mahsulot["material"])

# sort qilish kere
    # lst=[]        
    # a=input("material ")
    # for mahsulot in data:
    #     if a==mahsulot['material'] and mahsulot["is_available"]==1:
    #         lst.append(mahsulot)
    # lst.sort(key=lambda x: x["price"]) 
    # print(lst)        
           
    # for mahsulot in data:
    #     if mahsulot["is_available"]==0 and mahsulot["price"]<1000:
    #         print(mahsulot["material"])


# with open("talaba.json","w") as ptr:
#     dct=[
#     {"name": "Sardor", "grades": [90, 85, 80]},
#     {"name": "Gulnoza", "grades": [100, 95, 98]}
#     ]
#     json.dump(dct,ptr,indent=4)
# with open("talaba.json") as ptr:
#     data=json.load(ptr)
#     for student in data:
#        orta=0
#        a=sum(student["grades"])/len(student["grades"])
#        print(student['name'], round(a,2))

# with open("users.json","w")as ptr:
#     lst={
#   "users": [
#     {"name": "Aziza", "role": "user"},
#     {"name": "Farrux", "role": "admin"},
#     {"name": "Dilshod", "role": "admin"}
#   ]
# }
#     json.dump(lst,ptr,indent=4)
# with open("users.json") as ptr:
#     pp=[]
#     data=json.load(ptr)
#     for i in data['users']:
#         if i["role"]=="admin":
#                 pp.append(i["name"])
#     print(pp)      
# 
with open("categories.json","w") as ptr:
    lst={
  "categories": {
    "Ichimliklar": ["Cola", "Fanta"],
    "Mevalar": ["Olma", "Banan", "Shaftoli"],
    "Non": ["Bulochka"]
  }
  }      
    json.dump(lst,ptr,indent=4)
with open("categories.json") as ptr:
    data=json.load(ptr)
    lsr={}
    for i in data["categories"]:
        lsr[i]=len(i)
    print(lsr)    
    print(max(lsr, key=lsr.get))      