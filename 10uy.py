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


def search_by_genre(cinema: dict, genre: str) -> list:
    lst=[]
    for film in cinema:
        if film["genre"]==genre:
            lst.append(film["title"])
    return lst        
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
		lst=[]
        for id in active_users:
             if id not in lst
active_users = ['U1001', 'U1002', 'U1003', 'U1004', 'U1001'] 
new_users = ['U1003', 'U1005', 'U1006', 'U1002', 'U1007']
print(merge_unique_ids(active_users,new_users))
