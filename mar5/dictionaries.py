import math

list_of_people = [
    {
        "first_name":"mitch",
        "last_name":"krieger",
        "location":'new york',
        "age":33,
        "favorite_fruits":['mango','strawberry','kiwi']
    },
    {
        "first_name":"Marco",
        "last_name":"Holt",
        "location":'Atlanta',
        "age":20,
        "favorite_fruits":['pineapples','watermellon', 'grapes']
    },
    {
        "first_name":"Mehmet",
        "last_name":"Efe Oral",
        "location":'New York',
        "age":26,
        "favorite_fruits":['Fig','peach','strawberry']
    }
]

# print('first name is:', person['first_name'])
# person["number_of_siblings"] = 2


def get_introduction(person):
    person['person_printed'] = True
    print(f"My name is {person['first_name'].upper()} {person['last_name'].upper()} and one of my favorite fruits is {person['favorite_fruits'][0].upper()}")
    print('Info:')
    for key, value in human.items():
        print(f'\t{key}:{value}')
    

for human in list_of_people:
    get_introduction(human)
    

# for d in list_of_people:
#     print(d)


print(f"hello this is my program: {list_of_people[0]['first_name']} ")

print(math.sin(35))

