# a=input(">>> ")
# if a==a[::-1]:
#     print("polindrom")
# else:
#     print("polindrom emas")    

# a=int(input(">>> "))
# b=int(input(">>> "))
# c=int(input(">>> "))
# if a>b>c or a<b<c:
#     a*=2
#     b*=2
#     c*=2
# else:
#     a*=-1
#     b*=-1
#     c*=-1
# print(f"{a}  {b}  {c}")    

# a=int(input(">>> "))
# b=int(input(">>> "))
# c=int(input(">>> "))   
# count_m=0
# count_ma=0
# if a>0:
#     count_m+=1
# elif a<0:
#     count_ma+=1    
# if b>0:
#     count_m+=1
# elif b<0:
#     count_ma+=1    
# if c>0:
#     count_m+=1
# elif c<0:
#     count_ma+=1    
# print(f"{count_ma} ta manfiy  {count_m}ta musbat")


# lis [4]=int(input(">>> "))
#  max(lis)

# a=int(input(">>> "))
# if a%2==1:
#     print(f"{a} toq son")
# else:
#     print(f"{a} juft son")    


# a=int(input("balni kiriting>>> "))
# if a<0 or a>100:
#     print("Notogri ball")
# else:
#     if a>=90:
#         print("A")
#     elif a>70:
#         print("B")
#     elif a>50:
#         print("C")
#     else:
#         print("F")   
# 
# a=input("ID kiriting>>> ")
# b=slice(0,4)
# c=slice(4,8)
# print(f"{a[b]} yil {a[c]} raqam")

a=input("Email kiriting>>> ")
b=a.find('@')
c=len(a)
a=slice(b,c)
print(f"Domen: {a}")
