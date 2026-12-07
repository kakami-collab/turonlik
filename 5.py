# dct={
#     "ali": 95,
#     "bobur": 75,
#     "amir": 35,
#     "aziz": 100,
#     "salim": 60
# }
# a=input("talaba ismi ")
# if a in dct:
#     b=int(input("yangi bahosi "))
#     dct[a]=b
#     print(dct)
# else:
#     print("bunday talaba yoq")    



# dct={
#     "alumon": 9500,
#     "siment": 7500,
#     "olma": 3500,
#     "qalampir": 1000,
#     "taxta": 60000
# }
# a=input("Mahsulot nomi>>> ")
# if a in dct:
#     print("bunday mahsulot bor")
# else:
#     dct[a]=int(input("narxni kiriting>>> "))
#     print(dct)


# dct={
#     "alumon": 9500,
#     "siment": 7500,
#     "olma": 3500,
#     "qalampir": 1000,
#     "taxta": 60000
# }
# a=input("id sini kiriting>> ")
# if a in dct:
#     dct.pop(a)
#     print(dct)
# else:
#         print("bunday ID topilmadi")

# dct={
#     "alumon": 9500,
#     "siment": 7500,
#     "olma": 3500,
#     "qalampir": 1000,
#     "taxta": 60000
# }
# print(max(dct.items(),key=lambda x:x[-1]))


# dct={
#     "alumon": 950,
#     "siment": 70,
#     "olma": 30,
#     "qalampir": 1000,
#     "taxta": 60
# }
# print(sum(dct.values()))


# student = {
#     "name": "Aziz",
#     "age": 20,
#     "contact": {
#         "phone": "+998971234567",
#         "email": "aziz@mail.com"
#     }
# }
# print(f"Tel: {student["contact"]["phone"]}")


# d1 = {"olma": 5000, "banan": 7000}
# d2 = {"shaftoli": 8000, "olcha": 10000}
# d1.update(d2)
# print(d1)


orders = [
    {"customer": "Ali", "amount": 15000},
    {"customer": "Vali", "amount": 22000},
    {"customer": "Ali", "amount": 8000}
]
new={}
for i in orders:
    if i['customer'] in new:
        new['customer']+=i['amount']
    else:
        new[i['customer']]=i['amount']
print(new)            

# a=input(">>> ")




