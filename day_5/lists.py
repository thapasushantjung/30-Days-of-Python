from countries import countries as country_list
#          ╭──────────────────────────────────────────────────────────╮
#          │                   How To Create a List                   │
#          ╰──────────────────────────────────────────────────────────╯

from types import resolve_bases
from warnings import warn


lst = list()

print(len(lst))

fruits = ['banana', 'orange','mango','lemon']
vegetables = ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
animal_products = ['milk', 'milk', 'butter', 'yoghurt'] 
web_techs = ['HTML','CSS', 'JS','React','Redux','Node','MongoDB']
countries = ['FIinland', 'Estonia', 'Denmark', 'Sweden', 'Norway']

print('Fruits:', fruits)
print('Number of Fruits:',len(fruits))

print('Vegetables:',vegetables)
print('Number of Vegetables:', len(vegetables))

print('Animal Products:',animal_products)
print('Number of Animal Products',len(animal_products))

print('Web Technologies:',web_techs)
print('Number of Web Technologies:',len(web_techs))

print('Countries:',countries)
print('Number of Countries',len(countries))


lst = ['Sushant', 23, True, {'country':'Nepal', 'city':'Surkhet'}]
print(lst)

fruits = ['banana', 'orange', 'mango', 'lemon']
first_fruit = fruits[0]
print(first_fruit)

second_fruit = fruits[1]
print(second_fruit)

last_fruit = fruits[-1]
print(last_fruit)

second_last = fruits[-2]
print(second_last)

third_last = fruits[-3]
print(third_last)


#          ╭──────────────────────────────────────────────────────────╮
#          │                   unpacking list items                   │
#          ╰──────────────────────────────────────────────────────────╯

lst = ['item1', 'item2', 'item3', 'item4', 'item5']
first_item, second_item, third_item, *rest = lst
print(first_item)
print(second_item)
print(third_item)
print(rest)

first, second, third, *rest, tenth = [1,2,3,4,5,6,7,8,9,10]
print(first)
print(second)
print(third)
print(rest)
print(tenth)

countries = ['Germany', 'France', 'Belgium', 'Denmark', 'Finland', 'Norway' , 'Iceland', 'Estonia']
gr,fr,bg,sw,*scandic,es = countries

print(gr)
print(fr)
print(bg)
print(sw)
print(scandic)
print(es)


#          ╭──────────────────────────────────────────────────────────╮
#          │                slicing items from a list                 │
#          ╰──────────────────────────────────────────────────────────╯

fruits = ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[0:4]
all_fruits = fruits[0:]
all_fruits = fruits[::]
print(all_fruits)
orange_and_mango = fruits[1:3]
print(orange_and_mango)
print(fruits[::2])

#          ╭──────────────────────────────────────────────────────────╮
#          │                     MOdifying Lists                      │
#          ╰──────────────────────────────────────────────────────────╯

fruits = ['banana', 'orange', 'mango', 'lemon']
fruits[0] = 'avocado'
print(fruits)
last_index = len(fruits) -1
fruits[last_index] = 'lime'
print(fruits[last_index])

#          ╭──────────────────────────────────────────────────────────╮
#          │                  Adding Items In A List                  │
#          ╰──────────────────────────────────────────────────────────╯

fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.append('apple')
print(fruits)
fruits.append('lime')


#          ╭──────────────────────────────────────────────────────────╮
#          │               Inserting Items into a List                │
#          ╰──────────────────────────────────────────────────────────╯

fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.insert(2,'apple')
print(fruits)
fruits.insert(3,'lime')
print(fruits)

#          ╭──────────────────────────────────────────────────────────╮
#          │                Removing Items from a List                │
#          ╰──────────────────────────────────────────────────────────╯

fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.remove('banana')
print(fruits)
fruits.remove('lemon')
print(fruits)


#          ╭──────────────────────────────────────────────────────────╮
#          │                 Removing Items Using Pop                 │
#          ╰──────────────────────────────────────────────────────────╯
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.pop()
print(fruits)
fruits.pop(0)
print(fruits)

#          ╭──────────────────────────────────────────────────────────╮
#          │                 Removing Items Using Del                 │
#          ╰──────────────────────────────────────────────────────────╯

fruits = ['banana', 'orange', 'mango', 'lemon', 'kiwi', 'lime']
del fruits[0]
print(fruits)

del fruits[1]
print(fruits)

fruits = ['banana', 'orange', 'mango', 'lemon', 'kiwi', 'lime']
print(fruits)
del fruits[1:3]
print(fruits)

del fruits

# print(fruits) Unbound Error

#          ╭──────────────────────────────────────────────────────────╮
#          │                      Copying a List                      │
#          ╰──────────────────────────────────────────────────────────╯

fruits = ['banana', 'orange', 'mango', 'lemon']
fruits_copy = fruits.copy()
print(fruits_copy)

#          ╭──────────────────────────────────────────────────────────╮
#          │                       Joining List                       │
#          ╰──────────────────────────────────────────────────────────╯

positive_numbers = [1, 2, 3, 4, 5]
zero = [0]
negative_numbers = [-5, -4, -3, -2, -1]
integers = negative_numbers + zero + positive_numbers
print(integers)

fruits = ['banana', 'orange', 'mango', 'lemon']
vegetables = ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
fruits_and_vegetables = fruits + vegetables
print(fruits_and_vegetables)


#          ╭──────────────────────────────────────────────────────────╮
#          │               Joning using extend() method               │
#          ╰──────────────────────────────────────────────────────────╯

num1 = [0, 1, 2, 3]
print(num1)
num2 = [4, 5, 6]
num1.extend(num2)
print(num1)


positive_numbers = [1, 2, 3, 4, 5]
zero = [0]
negative_numbers = [-5, -4, -3, -2, -1]

positive_numbers.extend(zero)
positive_numbers.extend(negative_numbers)
print(positive_numbers)

#          ╭──────────────────────────────────────────────────────────╮
#          │                 Counting Items in a List                 │
#          ╰──────────────────────────────────────────────────────────╯

fruits = ['apple', 'apple', 'custard apple', 'banana', 'mango', 'papaya', 'pomegranete', 'peach', 'guave', 'fig', 'watermelon', 'watermelon', 'pineapple', 'watermelon', 'wood apple',  'wood apple', 'apricot', 'dates', 'pear']

print(fruits.count('apple'))
print(fruits.count('wood apple'))
print(fruits.count('watermelon'))


#          ╭──────────────────────────────────────────────────────────╮
#          │                 Finding Index of an Item                 │
#          ╰──────────────────────────────────────────────────────────╯

fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits.index('banana'))


#          ╭──────────────────────────────────────────────────────────╮
#          │                     Reversing a List                     │
#          ╰──────────────────────────────────────────────────────────╯

fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.reverse()
print(fruits)

#          ╭──────────────────────────────────────────────────────────╮
#          │                    Sorting List Items                    │
#          ╰──────────────────────────────────────────────────────────╯

fruits = ['banana', 'mango', 'lemon', 'orange']
fruits.sort() # Ascendign Order
print(fruits)
fruits.sort(reverse=True) # Descending Order
print(fruits)

fruits = ['banana', 'mango', 'lemon', 'orange']
print(sorted(fruits))

# 1
lst = list()

# 2
list_of_five_items = ['hand','finger', 'nose', 'mouth', 'heart', 'foot','knee']
print(list_of_five_items)

# 3
print(len(list_of_five_items))

# 4
print(list_of_five_items[0])
print(list_of_five_items[(int(len(list_of_five_items)/2))])
print(list_of_five_items[-1])

# 5
mixed_data_types = ['Sushant Thapa', 23, 5.4, False, 'Birendranagar-10']
print(mixed_data_types)

# 6
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
print(it_companies)
print(len(it_companies))
print(it_companies[0])
print(it_companies[(int(len(it_companies)/2))])
print(it_companies[-1])


# 10
it_companies[2] = 'Claude'
print(it_companies)
it_companies.append('Symlink')
print(it_companies)

# 12
it_companies.insert(int(len(it_companies)/2),'BlueBerry')
print(it_companies)

# 13
it_companies[0] = it_companies[0].upper()
print(it_companies)

# 14
it_companies = [company + '#; ' for company in it_companies]
print(it_companies)

# 15
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
print(it_companies.index('IBM'))

# 16
it_companies.sort()
print(it_companies)

# 17
it_companies.sort(reverse=True)
print(it_companies)

# 18
print(it_companies[:3])
print(it_companies)

# 19
print(it_companies[-3:])

# 20
print(it_companies[int(len(it_companies)/2)])

# 21
print(it_companies)
del it_companies[0]
print(it_companies)

# 22
del it_companies[int(len(it_companies)/2)]
print(it_companies)

# 23
del it_companies[-1]
print(it_companies)

# 24
del it_companies[:]
print(it_companies)

# 25
del it_companies

# 26 
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node', 'Express', 'MongoDB']
print(front_end + back_end)
front_end.extend(back_end)
print(front_end)

# 27
full_stack = front_end.copy()
print(full_stack)

#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercise: Level 2                     │
#          ╰──────────────────────────────────────────────────────────╯

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

# Sorting list

ages.sort()

print(ages)

# adding the min and max age to the list

max = ages[-1]

print(ages[0])

ages.append(ages[0])

ages.append(max)

print(ages)

# Finding the median 
sorted_item = sorted(ages)

n = len(sorted_item)

middle = n // 2 

if n % 2 == 0:
    median = (ages[middle] + ages[middle-1]) / 2
else:
    median = ages[middle]

print(median)

# Finding the average

totol = 0

for age  in ages:
    totol += age

avg = totol/n

print(avg)

# finding range of the ages

range = sorted_item[-1] - sorted_item[0]

print(range)

# finding the value of (min - average) and (max - average), use abs() method  
# 1. Divide the countries list into two equal lists if it is even if not one more country for the first half.
min_sub_avg = ages[0] - avg
max_sub_avg = ages[-1] - avg

print(ages)
print(abs(min_sub_avg))
print(abs(max_sub_avg))

num_country = len(country_list)
middle = num_country // 2
first_half = country_list[0:middle]
print(first_half)
print(len(first_half))
second_half = country_list[middle:-1]
print(second_half)
print(len(second_half))

if num_country % 2 == 0:
    print(country_list[middle-1])
    print(country_list[middle])
else:
    print(country_list[middle])


# 1. ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']. Unpack the first three countries and the rest as scandic countries.

countries = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']

first,second,third,*scandic_countries = countries
