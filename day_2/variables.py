
# Day 2: 30 Days of python Programming

first_name = 'Sushant'
last_name = 'Thapa'
full_name = 'Sushant Thapa'
country = 'Nepal'
city = 'Surkhet'
age = 23
year = 2026
is_married = False
is_true = True
is_light = True
college, keyboard, monitor = 'KCC', 'Ajazz','Koorui'

# 1. Check the data type of all your variables using type() built-in function 

print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light))
print(type(college))
print(type(keyboard))
print(type(monitor))

# 2. Using the len() built-in function, find th length of all variable one by one

print(len(first_name))
print(len(last_name))
print(len(full_name))
print(len(country))
print(len(city))
print(len(college))
print(len(keyboard))
print(len(monitor))

# 3. Compare the length of your first name and your last name

print(len(first_name)== len(last_name))

# 4. Declare 5 as num_one and 4 as num_two

num_one = 5
num_two = 4

# 5. Add num_one and num_two and assign the value to a variable total

total = num_one + num_two

# 6. Subtract num_two from num_one and assign the value to a variable diff


diff = num_one - num_two

# 7. Multiply num_two and num_one and assign the value to a variable product

product = num_one * num_two

# 8. Divide num_one by num_two and assign the value to a variable division

division = num_one / num_two


# 9. Use modulus division to find num_two divided by num_one and assign the value to a variable remainder

remainder = num_two % num_one

# 10. Calculate num_one to the power of num_two and assign the value to a variable exp 

exp = num_one ** num_two

# 11. Find floor division of num_one by num_two and assign the value to a variable floor_division

floor_division = num_one // num_two

'''
12. The radius of a circle is 30 meters
    1. Calculate the area of a circle and assign the value to a variable name of area_of_cicle
    2.Calculate the circumference of a circle and assign the value to a variable name of circum_of_circle
    3.Take radius as user input and calculate the area
'''

radius = 30

area_of_circle = 3.14 * radius ** 2

circum_of_circle = radius * 2.

radius = int(input("Enter the radius of a circle: "))

area_of_circle = 3.14 * radius ** 2

# 13. Use the built-in input function to get first name, last name, country and age from a user and store the value to their corresponding variable names

first_name, last_name, country, age = input("Enter your first name:"), input("Enter your last name:"), input("Enter your Country's name: "), input("Enter your age:")



