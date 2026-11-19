
from enum import unique

from countries import countries as country_list
from countries_data import country_data
#          ╭──────────────────────────────────────────────────────────╮
#          │                        While Loop                        │
#          ╰──────────────────────────────────────────────────────────╯


count = 0
while count < 5:
    print(count)
    count = count + 1
else:
    print(count)


#          ╭──────────────────────────────────────────────────────────╮
#          │               Break and Continue - Part 1                │
#          ╰──────────────────────────────────────────────────────────╯


count = 0
while count < 5:
    print(count)
    count = count + 1
    if count == 3:
        break


count = 0
while count < 5:
    if count == 3:
        count += 1
        continue
    print(count)
    count +=1


#          ╭──────────────────────────────────────────────────────────╮
#          │                         For Loop                         │
#          ╰──────────────────────────────────────────────────────────╯

numbers = [0, 1, 2, 3, 4, 5, 6, 7]
for number in numbers:
    print(number)

language = 'Python'
for letter in language:
    print(letter)

for i in range(len(language)):
    print(language[i])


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

for key, value in person.items():
    print(key,value)

numbers = (0, 1, 2, 3, 4, 5)
for number in numbers:
    print(number)
    if number == 3:
        break


numbers = (0, 1, 2, 3, 4, 5)
for number in numbers:
    print(number)
    if number == 3:
        continue
    print('Next number should be ', number + 1) if number != 5 else print('loop\'s end ')
print('outside loop')


#          ╭──────────────────────────────────────────────────────────╮
#          │                    The Range Function                    │
#          ╰──────────────────────────────────────────────────────────╯

lst = list(range(11))
print(lst)
st = set(range(1,11))
print(st)

lst =  list(range(0,11,2))
print(lst)

st = set(range(0,11,2))
print(st)

lst =  list(range(11,0,-2))
print(lst)


for number in range(11):
    print(number)

#          ╭──────────────────────────────────────────────────────────╮
#          │                     Nested for loops                     │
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

for key in person:
    if key == 'skills':
        for skill in person['skills']:
            print(skill)


#          ╭──────────────────────────────────────────────────────────╮
#          │                         For Else                         │
#          ╰──────────────────────────────────────────────────────────╯

for number in range(11):
    print(number)
else:
    print('The loop stops at', number)



#          ╭──────────────────────────────────────────────────────────╮
#          │                           Pass                           │
#          ╰──────────────────────────────────────────────────────────╯
for number in range(6):
    pass


#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Level 1                    │
#          ╰──────────────────────────────────────────────────────────╯

# No 1
number = 0
while number <= 10:
    print(number)
    number += 1

# No 2
number = 10
while number >= 0:
    print(number)
    number -= 1
print(']')

# No 3
for number in range(8):
    for num in range(number):
        print(num)

# No 4
for number in range(8):
    print('#'* number)

# No 5
for number in range(8):
    str = ''
    for number in range(9):
        str = str + '# '
    print(str)

# No 6
print('\n')
for number in range(11):
    print(f'{number} x {number} =', number * number)

# No 7
lst = ['Python', 'Numpy', 'Pandas', 'Django', 'Flask']

# No 8
for val in lst:
    print(val)

# No 9
for number in range(0,101,2):
    print(number)

# No 10
for number in range(1,100,2):
    print(number)


#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Level 2                    │
#          ╰──────────────────────────────────────────────────────────╯

# No 1
sum = 0
for number in range(101):
    sum = sum + number
print(sum)

# No 2
even_sum = 0
odd_sum = 0
for number in range(0,101,2):
    even_sum = even_sum + number
    if number < 100:
        odd_sum = odd_sum + number + 1
print('The sum of all evens is',even_sum)
print('The sum of all odds is',odd_sum)

#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Level 3                    │
#          ╰──────────────────────────────────────────────────────────╯


# No 1
for country in country_list:
    pass
    # print(country)

for country in country_list:
    if 'land' in country:
        print(country)

# No 2
fruits = ['banana', 'orange', 'mango', 'lemon']
len_fruits = len(fruits)
for num in range(len_fruits-1,-1,-1):
    print(fruits[num])

# No 3.1
languages = []
for countries in country_data:
    for key in countries:
        if key == 'languages':
            languages += countries[key]

print('The total number of languages in the data is', len(languages))
print('Total Languages',languages)

# No 3.2
unique_languages = list(set(languages))
print('The total number of unique languages in the data is', len(unique_languages))
print('Unique Languages',unique_languages)

most_spoken_language = ''
max_count = 0
for u_language in unique_languages:
    count = 0
    for language in languages:
        if u_language == language:
            count += 1
    if count > max_count:
        most_spoken_language = u_language
        max_count = count


print(most_spoken_language)
print(max_count)

# No 3.3

country_population = {}
for countries in country_data:
    for key in countries:
        if key == 'population':
            country_population[countries['name']] = countries[key]

print(country_population)
print('\n\n\n')

top_ten_country_population = {}

for num in range(0,10):
    max_value = 0
    country = ''
    for key,value in country_population.items():
        is_maximum = True
        for key1,value2 in country_population.items():

            if value2 > value:
                is_maximum = False
                break;
        if is_maximum:
            max_value = value
            country = key
    top_ten_country_population[country] = max_value
    country_population.pop(country)

print(top_ten_country_population)




