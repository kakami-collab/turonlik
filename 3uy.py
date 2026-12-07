# a=[1, 'abcd', 3, 1.2, 4, 'xyz', 5, 'pqr', 7, -5, -12.22]
# summ=0
# for i in a:
#     if type(i)==int:
#         summ+=1
# print(f"{summ}")

# 2
# a=[1, 'abcd', 3, 1.2, 4, 'xyz', 5, 'pqr', 7, -5, -12.22]
# b=[]
# for i in a:
#     if type(i)==int:
#         b.append(i)
           
# print(max(b))

# 3
# a=['abc', 'xyz', "bo'lib", 'aba', '1221']
# count=0
# for i in a:
#     if len(i)>=2:
#         if i[0]==i[len(i)-1]:
#             count+=1
# print(count)           
# 4
# a=[True, "Salom", 5, 5.6]
# for i in a.copy():
#     a.append(type(i))
#     a.remove(i)
# print(a)  
# 
# 5
# a=[7, 8, 1, 3, 4, 6, 7, 5]
# b=[]
# c=0
# for i  in a:
#     if c%2:
#         b.append(i*i*i)
#     else:
#         b.append(i*i)    
#     c+=1
# print(b)    

# 6
# a=[2, 1, -4, -9, 0, -5, 8, 3]
# a.sort(reverse=-1)
# b=a.count(max(a))
# print(a[b])
# 7
# a=[1, 1, 3, 4, 4, 5, 6, 7]
# b=[0, 1, 2, 3, 4, 4, 5, 7, 8]
# # orta=(sum(a)+sum(b))/(len(a)+len(b))
# print((sum(a)+sum(b))/(len(a)+len(b)))
# 8
# a=["ada", 212, False, 4567, "aziza"]
# for i in a:
#     i=str(i)
#     if i[0]==i[len(i)-1]:
#         print(f"{i} -> palindrom")
#     else:
#         print(f"{i} -> palindrom emas")    

# 9
# a=['p', 'q']
# n = 5
# a=a*n
# print(a)

# 10
# -------------------------------------------
# a=[1, 4, 7, 9]
# count_o=0
# count_k=0

# b=len(a)
# k=0
# for i in a:
    
#     if i>k:
#         count_o+=1
#     if i<k:
#         count_k+=1
#     k=i  
# if count_o==b-1:
#     print("osish")
# elif count_k==b-1:
#     print("kamayish")                 
# else:
#     print("tartibsiz")


# 11
# lst=[3,4,0,0,0,6,2,0,6,7,6,0,0,0,9,10,7,4,4,5,3,0,0,2,9,7,1]        
# for i in lst.copy():
#   if i==0:  
#     lst.remove(i)
#     lst.append(0)
# print(lst)



# 12
# a=[[2, 15, 4], [19, 24, 11], [7, 9, 5], [10, 3, 1]]
# m=0
# for i in a:
#     while m<len(i):
#         if m%2:
#             i[m]=i[m]**2
#         m+=1
#     m=0 
# print(a)   

# 13
# -------------------------------------------------
# a=[10, 20, [300, 400, [5000, 6000], 500], 30, 40]
# m=0
# for i in a:
#     while m<len(i):
#         if i[m]==6000:
#             a.append(7000)
#             m+=1
#     m=0 
# print(a)            

# tpl=("salom", "qalesan","men", "sen")

# lst=[i for i in tpl if len(i)>=5]
# print(lst)




# tpl=["ada", 212,False,4567,"aziza"]
# lst=[list(i) for i in tpl]
# for i in tpl:
#     lst.append(list(i))
# print(lst)

# for i in tpl:
#     i=str(i)
#     if i==i[::-1]:
#         print("polim")
#     else:
#         print("nopolim")    



# tpl=[(1,3),(0,0,2),(1,1,1),(0,4),(1,9)]
# lst=[sum(i) for i in tpl]
# print(lst)


# tpl=[(1,2,3),(2,2),(3,0,0)]
# lpl=list(tpl)
# lpl=lpl[::-1]
# tpl=tuple(lpl)
# print(tpl)


# tpl=[(1,2),(3,4),(8,9)]
# new=[x for i in tpl for index,x in enumerate(i) if index==0 ]
# mew=[x for i in tpl for index,x in enumerate(i) if index==1]
# tpl.clear()
# new=tuple(new)
# mew=tuple(mew)
# tpl.append(new)
# tpl.append(mew)
# print(tpl)
# list(i) for i in tpl 
tpl=[(0,2,0,0),(0,3,2,2),(1,3,2,4,3),(4,1,2,4)]
new=[]
for i in new:
    i=list(i)
    for c,x in enumerate(i):
        y=i.count(x)
        new.insert(c,y)
        

print(new)