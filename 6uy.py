def maxx(aa:int,bb:list):
    bb.sort(key=lambda x: x["price"], reverse=True)
    x=0
    while(x<aa):
        print(bb[x])
        x+=1



# b=int(input(">>>"))
# a=[
#     {"name":"bread","price":100},
#     {"name":"wine","price":138},
#     {"name":"meat","price":15},
#     {"name":"water","price":1}
# ]
# maxx(b,a)



# def pele(c: int, d: int):
#     print(c)
#     xxx = 0

#     while c/2 > d:
#         c = c / 2
#         print(c)
#         xxx += 1

#     print(xxx)

# a = int(input(">>> "))
# b = int(input(">>> "))

# pele(a, b)





def cash_machine(L1: list, L2: list):
    a = 0
    b = 0

    for i in range(len(L1)):
        if L1[i] == "share" and L2[i] == "share":
            a += 5
            b += 5

        elif L1[i] == "share" and L2[i] == "steal":
            a += 2
            b += 6

        elif L1[i] == "steal" and L2[i] == "share":
            a += 6
            b += 2

        else:
            a += 3
            b += 3

    return [a, b]

L1 = ["steal", "steal", "steal"]
L2 = ["share", "share", "steal"]

print(cash_machine(L1, L2))
