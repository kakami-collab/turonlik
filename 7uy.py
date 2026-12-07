# def funksiya(a:str):
#     b=["yanvar","fevra","mart","aprel","moy","iyun","iyul","augus","sentabr","oktabr","noyabr","december"]
#     natija=(f"{a[:3:]} { b[(int(a[3])*10+int(a[4]))-1]} {a[5::]}")
#     print(natija)
    



# a=str(input("tugilgan sanayiz:"))
# funksiya(a)



# data=[
#     ("user1" ,50),
#     ("user2",60),
#     ("user1",40),
#     ("user3",30)
# ]

# dct={}
# for i in data:
#     if i[0] not in dct:
#         dct[i[0]]=i[1]
#     else:
#         dct[i[0]]+=i[1]
        
# print(max(dct, key=dct.get))



def calculate_class_averages(scores: dict[str,list]) -> dict: 
     natija={}
     for key, qiymat in scores.items():
          if len(qiymat)==0:
               natija[key]=0
          else:
               c=sum(qiymat)/len(qiymat)
               natija[key]=int(c+0.5)
     return natija               
               
               


# scores = { "Class A": [90.5, 0, 70.8], "Class B": [100, 50.6, 75.2], "Class C": [45, 67.5], "Class D": [89.9, 90.1, 91.0] }

# print(calculate_class_averages(scores)) 
# # Output: {'Class B': 90, 'Class C': 75}

def max_movies_to_watch(movies: list) -> tuple:
    		pass


# hayolimga hech narsa kelmadi agar ulgursam telegramdan tashavoraman


# movies = [(1, 4), (3, 5), (0, 6), (5, 7), (8, 9), (5, 9)] 
# print(max_movies_to_watch(movies)) 
# # Output: (3, [(1, 4), (5, 7), (8, 9)])


