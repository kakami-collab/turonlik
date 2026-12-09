def majority_element(nums: list) -> int:
    dct={}
    for son in nums:
        if son>0 and son not in dct:
            dct[son]=1
        else:
            dct[son]+=1
    if len(dct)==0:
        return -1
    else:
        return max(dct, key= dct.get)            


# nums = [2, 2, 1, 1, 1, 2, 2]
# print(majority_element(nums))
# Output: 2


# print(majority_element([3, 3, 4]))
# # Output: 3

# print(majority_element([1, 1, 2, 2, 2, 3]))
# # Output: 2

# print(majority_element([5, 5, 5, 1, 2]))
# # Output: 5

# print(majority_element([7]))
# # Output: 7

# print(majority_element([]))
# # Output: -1


# def search_by_genre(cinema: dict, genre: str) -> list:
#     lst=[]
#     for film in cinema:
#         if film["genre"]==genre:
#             lst.append(film["title"])
#     return lst        
# Test ma’lumotlari:
# cinema = [
#     {"title": "Avatar", "genre": "Fantastika", "price": 40000},
#     {"title": "Sherlock", "genre": "Detektiv", "price": 30000},
#     {"title": "Oq yo‘l", "genre": "Drama", "price": 25000},
#     {"title": "Dune", "genre": "Fantastika", "price": 35000}
# ]

# print(search_by_genre(cinema, "Fantastika"))
# # Output:
# # [
# #   {"title": "Avatar", "genre": "Fantastika", "price": 40000},
# #   {"title": "Dune", "genre": "Fantastika", "price": 35000}
# # ]

# print(search_by_genre(cinema, "Drama"))
# # Output:
# # [{"title": "Oq yo‘l", "genre": "Drama", "price": 25000}]

# print(search_by_genre(cinema, "Komediya"))
# # Output:
# # []


# print(search_by_genre([], "Boevik"))
# # Output: []

# print(search_by_genre(cinema, "Detektiv"))
# Output: [{"title": "Sherlock", "genre": "Detektiv", "price": 30000}]


def merge_unique_ids(active_users: list, new_users: list) -> list:
    natija = []

    for i in active_users + new_users:
        if i not in natija:
            natija.append(i)

    return natija

active_users = ['U1001', 'U1002', 'U1003', 'U1004', 'U1001']

new_users = ['U1003', 'U1005', 'U1006', 'U1002', 'U1007']
print(merge_unique_ids(active_users, new_users))
# def sorted_by_price(products: list) -> list:
	  
#        products.sort(key= lambda x: int(x[1]) ,reverse=-1)
#        return products
        
# products = [
#     ('Olma', '12000', '50'),
#     ('Banan', '8000', '100'),
#     ('Gilos', '15000', '70'),
#     ('Apelsin', '9000', '80'),
#     ('Anor', '30000', '20'),
#     ('Uzum', '20000', '40'),
#     ('Tarvuz', '25000', '15'),
#     ('Shaftoli', '18000', '60'),
#     ('Qovun', '40000', '25'),
#     ('Qulupnay', '35000', '10')
# ]
# print(sorted_by_price(products))


# def are_numbers_ascending(text: str) -> bool:
#      new=[int(i) for i in text.split() if i.isdigit() ]
#      if sorted(new)==new:
#          print(sorted(new))
#          return True
#      else:
#          print(sorted(new))
#          return False 
     
# a=input(">>> ")
# print(are_numbers_ascending(a))
