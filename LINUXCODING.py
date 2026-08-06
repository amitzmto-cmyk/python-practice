print("Hello Python World")
print("Hello Linux")
name='somaya mega'
#to make a capital letter of name and title
print(name.title())
#to create a list
bicycle=["handle","tire","pedal","seat"]
print(bicycle)
#to view the first item in a list
print(bicycle[0])
#to view the last item in list
print(bicycle[-1].title())
#to change the 1st item in a list
bicycle[0]="chain"
print(bicycle)
#to add a new item in a list
bicycle.append('handle')
print(bicycle)
#to remove a items from the list
del bicycle[1]
print(bicycle)
popped_bicycle=bicycle.pop()
print(bicycle)
print(popped_bicycle)
del_bicycle=bicycle.pop(0)
print(bicycle)
print(del_bicycle)
bicycle.remove('seat')
print(bicycle)
cars=['bmw','audi','toyata','subaru']
cars.sort()
print(cars)
cars.sort(reverse=True)
print(cars)
cars=['bmw','audi','toyata','subaru']
print("Here is the original list:")
print(cars)
print("\nHere is the sorted list:")
print(sorted(cars))
print("\nHere is the sorted list again:")
print(cars)
cars.reverse()
print(cars)
len(cars)
print (len(cars))
fruits=['mango','apple','kiwi']
for fruit in fruits:
    print(fruit)
for fruit in fruits:
    print(f"{fruit.title()}, this is a good fruit!")
    print(f"i like {fruit.title()} very much.\n")
print(fruit)
for value in range(1,5):
    print(value)
squares=[]
for value in range(1,11):
    square=value**2
    squares.append(square)
print(squares)
digits=[1,2,3,4,5,6,7,8,9,0]
print(min(digits))
print(max(digits))
print(sum(digits))
players=['charles','martina','michael','florence','eli']
print(players[0:3])
print(players[1:4])
my_foods=['pizza','kfc','momo']
friends_foods=my_foods[:]
print("My favorite foods are.")
print(my_foods)
print("\nMy friends favorite foods are.")
print(friends_foods)
cars=('audi','bmw','subaru','toyota')
for car in cars:
    if car=='bmw':
        print(car.upper())
    else:
        print(car.title())
cars=['audi']
car =='bmw'
if car is not cars:
    print(f"this car is not in the list")
banned_users=['andrew','carolina','david']
user='maria'
if user not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")
    age=20
    if age>=18:
        print("You are old enough to vote!")

age=12
if age <4:
    print("Your admission cost is $0")
elif age <18:
    print("Your admission cost is $25")
else:
    print("Your admission cost is $40")

age=12
if age<4:
    price=0
elif age <18:
    price=25
else:
    price=40
    print(f"your adimission cost is $(price).")
    
age=67
if age<4:
    price=0
elif age <18:
    price=25
elif age <65:
    price=40
else:
    price=20
print(f"Your admission cost is ${price}")   

list = [1,2,3,4,5]
print(list)
students= ["somaya","mega","10th","grade",11]
print(students)
print(type(students))
print(students[0])
print(len(students))
#ERRORprint(students[5])
print(students[:4])
print(students[1:4])
print(students[1:])
students.append(12)
print(students)
student = ['somaya','mega','apple','cat']
student.sort()
print(student)