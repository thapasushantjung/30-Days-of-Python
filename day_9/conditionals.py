#          ╭──────────────────────────────────────────────────────────╮
#          │                       if Condition                       │
#          ╰──────────────────────────────────────────────────────────╯

a = 3
if a > 0:
    print('A is a positive number')



#          ╭──────────────────────────────────────────────────────────╮
#          │                    If Else Condition                     │
#          ╰──────────────────────────────────────────────────────────╯


a = 3
if a > 0:
    print('A is a positive number')
else:
    print('A is a negative number')


#          ╭──────────────────────────────────────────────────────────╮
#          │                       If Elif Else                       │
#          ╰──────────────────────────────────────────────────────────╯

a = 0
if a > 0:
    print('A is a positive number')
elif a < 0:
    print("A is a negative number")
else:
    print('A is zero')

#          ╭──────────────────────────────────────────────────────────╮
#          │                        Short Hand                        │
#          ╰──────────────────────────────────────────────────────────╯

a = 3
print('A is a positive number') if a > 0 else print('A is a negative number')

#          ╭──────────────────────────────────────────────────────────╮
#          │                    Nested Conditions                     │
#          ╰──────────────────────────────────────────────────────────╯

a = 0
if a > 0:
    if a % 2 == 0:
        print('A is a positive and even integer')
    else:
        print('A is a positive number')
elif a == 0:
    print('A is a zero')
else:
    print('A is a negative number')

#          ╭──────────────────────────────────────────────────────────╮
#          │            If Condition and Logical Operators            │
#          ╰──────────────────────────────────────────────────────────╯

a = 0
if a > 0 and a % 2 == 0:
    print('A is a positive and even integer')
elif a > 0 and a % 2 != 0:
    print('A is a positive number')
elif a == 0:
    print('A is a zero')
else:
    print('A is a negative number')


#          ╭──────────────────────────────────────────────────────────╮
#          │               If and Or Logical Operators                │
#          ╰──────────────────────────────────────────────────────────╯

user = 'James'
access_level = 3
if user == 'admin' or access_level >= 4:
    print('Access granted!')
else:
    print('Access Denied!')


# #          ╭──────────────────────────────────────────────────────────╮
# #          │                    Exercises: Level 1                    │
# #          ╰──────────────────────────────────────────────────────────╯
#
# # NO 1
# age = input('Enter your age:') 
# age = int(age)
# if age >= 18:
#     print('You are old enough to drive')
# else:
#     print('You are missing', 18 - age, 'years to be old enough to drive')
#
#
# # NO 2
# my_age = 30
# your_age = int(input('Enter your age: '))
#
# if my_age > your_age or your_age > my_age:
#     if abs(my_age - your_age) == 1:
#         print('Only a year Difference')
#     else:
#         print(abs(my_age - your_age),'years difference.')
# else:
#     print('Our age is the same.')
#
# # NO 3
# a = int(input('Enter number one: '))
# b = int(input('Enter number two: '))
#
# if a > b:
#     print(a, 'is greater than', b)
# elif b > a:
#     print(b, 'is greater than', a)
# else:
#     print(a, 'is equal to', b)
#
#
# #          ╭──────────────────────────────────────────────────────────╮
# #          │                    Exercises: Level 2                    │
# #          ╰──────────────────────────────────────────────────────────╯
#
# # No 1
#
# grade = int(input('Enter the score to get the grade: '))
#
# if grade >= 90 and grade <= 100:
#     print('You\'ve got grade A ')
# elif grade >= 80 and grade < 90:
#     print('You\'ve got grade B ')
# elif grade >= 70 and grade < 80:
#     print('You\'ve got grade C ')
# elif grade >= 60 and grade < 70:
#     print('You\'ve got grade D ')
# elif grade >= 0 and grade < 60:
#     print('You\'ve got grade F ')
# else:
#     print('Enter correct scores!')
#
# # No 2
#
# month = input('Enter the month: ').strip().lower()
#
# if month == 'september' or month == 'october' or month == 'november':
#     print('The season is Autumn')
# elif month == 'december' or month == 'january' or month == 'february':
#     print('The season is Winter')
# elif month == 'march' or month == 'april' or month == 'may':
#     print('The season is Spring')
# elif month == 'june' or month == 'july' or month == 'august':
#     print('The season is Summer')
# else:
#     print('Please enter the season right.')
#
# # No 3
#
# fruits = ['banana', 'orange', 'mango', 'lemon']
#
# fruit = input('Enter the fruit: ').strip().lower()
#
# if fruit in fruits:
#     print('That fruit already exist')
# else:
#     fruits.append(fruit)
#     print(fruits)


#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Level 3                    │
#          ╰──────────────────────────────────────────────────────────╯

person = {
        'first_name' : 'Sushant',
        'last_name' : 'Thapa',
        'age' : 23,
        'country' : 'Nepal',
        'is_married' : False,
        'skills' : ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
        'address' : {
            'street' : 'Birendranagar-12, Surkhet',
            'zipcode' : '40066'
            }
        }
if person['skills']:
    middle = len(person['skills']) // 2
    print(person['skills'][middle])

    if 'Python' in person['skills']:
        print('Python exists')
    else:
        print('Python doesn\'nt exist.')

    if len(person['skills']) == 2:
        if 'JavaScript' in person['skills'] and 'React' in person['skills']:
            print('He is a front end developer')
    elif len(person['skills']) == 3:
        if 'Node' in person['skills'] and 'Python' in person['skills'] and 'MongoDB' in person['skills']:
            print('He is a backend developer.')
    elif 'React' in person['skills'] and 'Node' in person['skills'] and 'MongoDB' in person['skills']:
        print('He is a fullstack developer.')
    else:
        print('Unknown title')

if person['is_married'] == True:
    print(f'{person["first_name"]} {person["last_name"]} lives in {person["country"]}. He is married')
else:
    print(f'{person["first_name"]} {person["last_name"]} lives in {person["country"]}. He is not married')
