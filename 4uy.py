# lst = [1, 2, 3, 5, 6, 7, 7]

# n =int(input(">>> "))

# for i in range(len(lst)):
#     for j in range(i + 1, len(lst)):
#         if lst[i] + lst[j] == n:

#             print(i, j)


        
# lst = [1, 4, 6, 8]
# new=[i*2 for i in lst]
# print(new)

# lst = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
# lst2=[list(i) for i in lst]
# for i in lst2:
#     i.pop(len(i)-1)
#     i.append(100)
# lst2=[ tuple(i) for i in lst2]
# print(lst2)


# lst = [(), (), ('',), (), ('a', 'b'), (), ('a', 'b', 'c'), (), ('d',)]

# new = []

# for i in lst:
#     if i:
#         new.append(i)

# print(new)



# lst = [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]

# lst.sort(key=lambda x: float(x[1]), reverse=True)

# print(lst)




# s = "python 3.0"
# t = tuple(s)
# print(t)


# lst = [1, 2, 3, 4]
# prefix = "emp"
# for index,soz in enumerate(lst):
#     lst[index]=prefix+str(soz)
# print(lst)


# gap = "salom aziz qalaysan"
# gap=gap.split()
# gap.sort(key=len)
# print(gap)


# lst = [12, 'salom', 4.5, 'dunyo', True]
# lst2=[i for i in lst if type(i)==str]
# lst2.sort()
# print(lst2)


# t = (-3, 5, 0, 9, -1, 4)
# new=[int(i) for i in t if i>0] 
# new=tuple(new)
# print(new)


# lst = ['salom', 23, 'dunyo', 5, 100, 'python']
# son=[i for i in lst if type(i)==int ]
# son.sort(reverse=True)
# print(son)
# soz=[i for i in lst if type(i)==str ]
# soz.sort()
# print(soz)


# lst = [(3, 10), (1, 20), (2, 30)]
# print(sorted(lst))



# lst = [1, 2, 3, 4]
# new=[i*i for i in lst ]
# print(new)

# lst = ['salom', 'dunyo', 'python']
# lst2=[i.title() for i in lst]
# print(lst2)

# t = (1, 2, 3, 4, 5)
# print(sum(t))
