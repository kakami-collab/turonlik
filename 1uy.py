import random
# 1-masala
# a=int(input(">>> "))
# i=1
# summa=0
# while i<=a:
#     summa+=i**i
#     print(f"{i}**{i}={i**i}<<<{summa}")
#     i+=1
# print(f">>>{summa}")
# 
# a=int(input(">>> "))
# i=1
# while i<201:
#     if a==i:
#         print(f"sizning yoshingiz {i}")
#     else:
#         print(f"{i}")    
#     i+=1      

# 2-masala
# a=100
# b=999
# while a<=999:
#     c=str(a)
#     if c[0]==c[1] or c[1]==c[2] or c[0]==c[2]:
#         print(f"{a}",end=" ")
#     a+=1    


# 3-masala
# a=int(input(">>> "))
# b=random.randint(1 , a)
# i=1
# while i<=3:
#     c=int(input("son kiriting>>> "))
#     if i==c:
#         print("winner winner chicken diner🎶")
#         exit()
#     elif i==3:
#         print("looser🙅‍♂️")    
#     i+=1    


# 4-masala
# yosh=int(input(">>> "))
# obuna=int(input(">>> "))
# print("asosiy narx 15$")
# summa=obuna*15
# print("yosh boyicha chegirma:")
# if yosh>50:
#     summa*=1.2
#     print("20%")
# else:
#     print("0%")
# print("obuna davomiyligi boyicha chegirma: ")
# if obuna>3:
#     summa*=1.1
#     print("10%")        
# else:
#     print("0%")
# print(f"Yakuniy narx: {summa}")       
# 
# 

# 5-masala
# a=input("password>>> ")
# b=len(a)
# if b<8:
#     print("parol qisqa")
#     exit()
# c=0
# for i in a:
#     if i.isalpha():     
#         if i.isupper():
#             c+=1
#             break

# if c==0:
#     print("katta harf yetishmayapdi")
#     exit()
# c=0
# for i in a:
#     if i.isalpha():
#         if i.islower():
#             c+=1
#             break
# if c==0:
#     print("kichik harf yetishmayapdi")
#     exit()
# c=0
# for i in a:
#     if i in "1234567890":
#         c+=1
#         break
# if c==0:
#     print("raqam yetishmayapdi")
#     exit() 
# c=0       
# for i in a:
#     if i.isalnum():
#         pass
#     else:
#         c+=1
# if c==0:
#     print("belgi yetishmayapdi")
# else:
#     print("password mukammal")        


# 6-masala
# a=input(">>> ")
# b=int(input("narxi >>>"))
# c=input(">>> ")
# d=int(input("narxi >>>"))
# e=input(">>> ")
# f=int(input("narxi >>>"))
# if b<50:
#     print(f"{a} aksiyasi arzon")
# elif b>100:
#     print(f"{a} aksiyasi qimmat")        
# else:
#     print(f"{a} aksiyasi ortacha")    
# if d<50:
#     print(f"{c} aksiyasi arzon")
# elif d>100:
#     print(f"{c} aksiyasi qimmat")        
# else:
#     print(f"{c} aksiyasi ortacha")    
# if f<50:
#     print(f"{e} aksiyasi arzon")
# elif f>100:
#     print(f"{e} aksiyasi qimmat")        
# else:
#     print(f"{e} aksiyasi ortacha")            

# a=input("film nomi>>> ")
# b=int(input("yoshingiz>>>"))
# if b<12:
#     print("'Animatsiya' yoki 'Oila' janrini tavsiya ")
# elif b<18:
#         print('"Action" yoki "Sarguzasht" janrini tavsiya ')
# elif b<60:
#       print('"Drama" yoki "Komediya" janrini tavsiya ')
# else:
#       print('"Dokumental" yoki "Klassik" janrini tavsiya ')


# a=int(input(">>> "))
# b=int(input(">>> "))
# c=int(input(">>> "))
# summ=a+b+c
# print(f"Jami: {summ}")
# if summ<100:
#     print("chegirma yoq")
# elif 100<summ<200:
#     print("chegirma: 10% ")
#     summ*=0.9
# elif summ<500:
#     print("Chegirma: 15%")
#     summ*=0.85
# else:
#     print("Chegirma: 20%")
#     summ*=0.8 
# print(f"yakuniy narx : {summ}")           

# a=int(input("C boyicha harorat kiriting "))
# a=a*(9/5)+32
# if a<35:
#     print(f"{a}=",end=" ")
#     print("Muzlash")
# elif 32<a<85:
#     print(f"{a}=",end=" ")
#     print("Yaxshi kun")
# else:
#     print(f"{a}=",end=" ")
#     print("Issiq")        