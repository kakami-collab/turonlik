import json

with open("oquvchilaar.json") as ptr:
    data=json.load(ptr)
    for filial in data["branches"]:
        print(filial["name"])
    print("__________2___________")
    for filial in data["branches"]:
        for odam in filial["students"]:

            if odam['course']=="Python":
                 print(odam['name'])
    print("__________3__________")  
    for flilial in data['branches']:
        print(flilial['name'], len(flilial['students']))
    print("__________4____________")
    for fii in data['branches']:
        for kishi in fii["students"]:
            pass
        

