import json

# ptr = open("orders.json")
# orders= json.load(ptr)

# # for i in data:
# #     som=0
# #     som=i["price"]*i["quantity"]
# #     print(som)

# # ptr.close()

# max_sum = 0
# max_customer = ""

# for order in orders:
#     total = 0

#     for item in order["items"]:
#         total += item["price"] * item["quantity"]

#     print(order["customer_name"], total)

#     if total > max_sum:
#         max_sum = total
#         max_customer = order["customer_name"]

# print("Eng katta buyurtma:", max_customer)
# print("Buyurtma summasi:", max_sum)



# with open("menu.json") as ptr:
#     menu= json.load(ptr)

#     for taom in menu:
       
#         if taom["category"]=="Pizza":
#             print(taom)
#     max_taom=max(menu, key=lambda x: x["price"])        
#     min_taom=min(menu, key=lambda x: x["price"])
#     print(f"eng qimmat taom {max_taom}")
#     print(f"eng arzon taom {min_taom}")

# with open("tickets.json") as ptr:
#     tickets=json.load(ptr)
#     som=0
#     for plan in tickets:
#         if plan["from"]=="Tashkent":
#             print(plan)
#             som+=plan["seats"]
#     print(f"qimmati {max(tickets , key= lambda x: x["price"])}")
#     print(f"arzoni {min(tickets, key= lambda x: x["price"])}")
#     print(f" orinlar soni {som}")


# with open("weather.json") as ptr:
#     obhavo=json.load(ptr)

#     for havo in obhavo:
#         print(havo["city"], havo["temperature"])

#     max_havo=max(obhavo, key=lambda x:x["temperature"])
#     min_havo=min(obhavo, key=lambda x:x["temperature"])
#     som = sum(x["temperature"] for x in obhavo) / len(obhavo)
# print(max_havo)
# print(min_havo)
# print(som)


with open("srudents.json") as ptr:
    dct={}
    talaba= json.load(ptr)
    for tal in talaba:
        print(tal["name"])
        for fan in tal["courses"]:
            if fan not in dct:
                dct[fan]=1
            else:
                dct[fan]+=1
    print(dct)                