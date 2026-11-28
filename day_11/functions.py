import math
import cmath
from countries_data import country_data
#          ╭──────────────────────────────────────────────────────────╮
#          │               Function without Parameters                │
#          ╰──────────────────────────────────────────────────────────╯

def generate_full_name ():
    first_name = 'Sushant'
    last_name = 'Thapa'
    space = ' '
    full_name = first_name + space + last_name 
    print(full_name)

generate_full_name ()

def add_two_numbers ():
    num_one = 2
    num_two = 3
    total = num_one + num_two
    print(total)

add_two_numbers()

#          ╭──────────────────────────────────────────────────────────╮
#          │           Function Returning a Value - Part 1            │
#          ╰──────────────────────────────────────────────────────────╯


def generate_full_name ():
    first_name = 'Sushant'
    last_name = 'Thapa'
    space = ' '
    full_name = first_name + space + last_name 
    return full_name

print(generate_full_name())

def add_two_numbers ():
    num_one = 2
    num_two = 3
    total = num_one + num_two
    return total

print(add_two_numbers())

#          ╭──────────────────────────────────────────────────────────╮
#          │                 Function with Parameter                  │
#          ╰──────────────────────────────────────────────────────────╯
#          ╭──────────────────────────────────────────────────────────╮
#          │                     Single Parameter                     │
#          ╰──────────────────────────────────────────────────────────╯

def greetings(name):
    message = name + ', welcome to Python for Everyone!'
    return message

print(greetings('Sushant'))

def square_number (x):
    return x * x

print(square_number(78))


#          ╭──────────────────────────────────────────────────────────╮
#          │                      Two Parameter                       │
#          ╰──────────────────────────────────────────────────────────╯

def generate_full_name(first_name, last_name):
    space = ' '
    full_name = first_name + space + last_name
    return full_name

print(generate_full_name('Sushant', 'Thapa'))


#          ╭──────────────────────────────────────────────────────────╮
#          │           Passing Arguments with Key and Value           │
#          ╰──────────────────────────────────────────────────────────╯

def generate_full_name(first_name, last_name):
    space = ' '
    full_name = first_name + space + last_name
    return full_name

print(generate_full_name(last_name= 'Thapa', first_name= 'Sushant'))


#          ╭──────────────────────────────────────────────────────────╮
#          │             Function with Default Parameters             │
#          ╰──────────────────────────────────────────────────────────╯

def greetings (name = 'Simran'):
    message = name + ', welcome to Python for Everyone!'
    return message

print(greetings())
print(greetings('Sushant'))

#          ╭──────────────────────────────────────────────────────────╮
#          │              Arbitrary Number of Arguments               │
#          ╰──────────────────────────────────────────────────────────╯

def sum_all_nums(*nums):
    total = 0
    for num in nums:
        total += num
    return total

print(sum_all_nums(2,3,4,5,6,7))
print(sum_all_nums(2,3,4,5,6,7,8,9,10,23))


#          ╭──────────────────────────────────────────────────────────╮
#          │ Default and Arbitrary Number of Parameters in Functions  │
#          ╰──────────────────────────────────────────────────────────╯

def generate_groups (team, *args):
    print(team)
    for i in args:
        print(i)

generate_groups('Sushant', 'Simran','Team-A')


#          ╭──────────────────────────────────────────────────────────╮
#          │           Arbitrary Number of Named Arguments            │
#          ╰──────────────────────────────────────────────────────────╯

def arbitrary_named_args(**args):
    print("I received an arbitrary number of arguments, totaling", len(args))
    print('They are provided as a dictionary in my function', type(args))
    print('Let\'s print them: ')
    for k, v in args.items():
        print(' * key:', k , 'value:', v)

arbitrary_named_args(name='sushant',age=23)


#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Day 11                     │
#          ╰──────────────────────────────────────────────────────────╯

# No 1
def add_two_numbers(a, b):
    return a + b

print(add_two_numbers(3,2))


# No 2
def area_of_circle(r):
    print('The area of circle is :', 3.14 * r * r)

area_of_circle(3)

# No 3
def add_all_nums(*args):
    sum = 0
    for num in args:
        sum +=num
    return sum
print(add_all_nums(2,3))
print(add_all_nums(2,4,5,6))


# No 4
def convert_celsius_to_fahrenheit(c):
    f = (c * (9/5)) + 32
    return f
print('The provided celsius is equivalent to', convert_celsius_to_fahrenheit(32),'fahrenheit.')


# No 5
def check_season(month):
    if month == 'september' or month == 'october' or month == 'november':
        return 'Autumn'
    elif month == 'december' or month == 'january' or month == 'february':
        return 'Winter'
    elif month == 'march' or month == 'april' or month == 'may':
        return 'Spring'
    elif month == 'june' or month == 'july' or month == 'august':
        return 'Summer'
    else:
        return 'Please enter the season right.'
print(check_season('april'))


# No 6
def calculate_slope(x1, y1, x2, y2):
    slope = (y2 - y1)/(x2 - x1) 
    return slope
print('The slope is:',calculate_slope(3,4,7,8))


# No 7
def solve_quadratic_eqn(a, b, c):

    if a == 0:
        if b == 0:
            return 'No solution' if c != 0 else 'Infinite Solution'
        return -c / b

    determinant = b**2 - 4*a*c
    
    if determinant == 0:
        return -b / 2*a
    elif determinant > 0:
        root1 = (-b + math.sqrt(determinant)) / (2*a) 
        root2 = (-b - math.sqrt(determinant)) / (2*a) 
        return(root1, root2)
    else:
        root1 = (-b + cmath.sqrt(determinant)) / (2*a) 
        root2 = (-b - cmath.sqrt(determinant)) / (2*a) 
        return(root1, root2)

print(solve_quadratic_eqn(1, 0, 4))
print(solve_quadratic_eqn(1, -5, 6))

# No 8
def print_list(*args):
    for arg in args:
        print(arg)


# No 9
def reverse_list(array):
    return (array[::-1])
print(reverse_list(['A', 'B', 'C']))
print(reverse_list([1, 2, 3, 4, 5]))


# No 10
def capitalize_list_items(lst):
    lst1 = []
    for value in lst:
        lst1.append(value.capitalize())
    return lst1
print(capitalize_list_items(['Animal', 'Ball', 'cat', 'dog']))


# No 11
def add_item(lst,*args):
    for value in args:
        lst.append(value)
    return lst

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(add_item(food_stuff, 'Meat'))
numbers = [2, 3, 7, 9]
print(add_item(numbers, 5))



# No 12
def remove_item(lst,*args):
    for value in args:
        if value in lst:
            lst.remove(value)
    return lst
food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(remove_item(food_stuff, 'Mango'))



# No 13
def sum_of_numbers(num):
    sum = 0
    for value in range(num + 1):
        sum += value
    return sum

print(sum_of_numbers(5))
print(sum_of_numbers(10))
print(sum_of_numbers(100))


# No 13
def sum_of_odds(num):
    sum = 0
    for value in range(1,num + 1, 2):
        sum += value
    return sum
print(sum_of_odds(5))



# No 14
def sum_of_even(num):
    sum = 0
    for value in range(0,num + 1, 2):
        sum += value
    return sum
print(sum_of_even(5))


#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Level 2                    │
#          ╰──────────────────────────────────────────────────────────╯


# No 1
def evens_and_odds(num):
    evens = 0
    odds = 0
    for value in range(0,num +1):
        if value % 2 == 0:
            evens += 1
        else:
            odds +=1
    return f'# The number of odds are {odds}\n# The number of evens are {evens}'
print(evens_and_odds(100))



# No 2
def factorial(num):
    fact = 1
    for value in range(1, num + 1):
        fact *= value
    return fact
print(factorial(10))



# No 3
def calculate_mean(lst):
    return sum(lst)/len(lst)
print('The mean of provided list is',calculate_mean([1,2,3,4,5]))

def calculate_median(lst):
    lst.sort()
    median = 0
    if len(lst) % 2 == 0:
        median = (lst[len(lst)//2] + lst[(len(lst)//2) - 1]) / 2
    else:
        median = lst[len(lst)//2]
    return median

print(calculate_median([1,2,3,4,5,6]))


def calculate_mode(lst):
    mode = 3* calculate_median(lst) - 2 * calculate_mean(lst)
    return mode
print(calculate_mode([2,4,5,5,6,7,7,9]))


def calculate_range(lst):
    lst.sort()
    maxx = lst[-1]
    least = lst[0]
    range = maxx - least
    return range
print(calculate_range([3,4,4,5,69,7,8,9,23,78]))

def calculate_variance(lst):
    mean = calculate_mean(lst)
    sum = 0
    for value in lst:
        sum += (value - mean)**2
    variance = sum / len(lst)
    return variance

print(calculate_variance([2, 4, 4, 4, 5, 5, 7, 9]))

def calculate_std(lst):
    variance = calculate_variance(lst)
    std = math.sqrt(variance)
    return std
print(calculate_std([2, 4, 4, 4, 5, 5, 7, 9]))


# No 4
def greet(name = 'Guest'):
    print(f'Hello {name}!')
greet()

# No 5
def show_args(**args):
    final_sen = '# Received:'
    for key,value in args.items():
        final_sen += f' {key}: {value},'
    print(final_sen[:-1])
show_args(name = 'ALice', age = 20, city = 'New York')


#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Level 3                    │
#          ╰──────────────────────────────────────────────────────────╯

# No 1
def is_prime(num):
    count = 0
    for value in range(1,num+1):
        if num % value == 0:
            count += 1
    if count == 2:
        return 'It is a prime number!'
    else:
        return 'It is a composite number!'
print(is_prime(24))
print(is_prime(23))

# No 2
def is_unique(lst):
    st = set(lst)
    if len(lst) == len(st):
        return 'All items are unique items in list.'
    else:
        return 'Items in the list are not unique'
print(is_unique([23, 23, 45]))
print(is_unique(['Mango', 'Guava', 'Apple', 'Banana', 'Mango']))
print(is_unique(['Mango', 'Guava', 'Apple', 'Banana']))


# No 3
def is_same_dt(lst):
    same = True
    for value in lst:
        for value1 in lst:
            if type(value) != type(value1):
                same = False
    return f'Same data type: {same}'

print(is_same_dt([1,'Hello']))
print(is_same_dt([1,2]))
print(is_same_dt(['a', 'b', 'c']))

# No 4
def is_valid_var(var):
    return f'Valid: {var.isidentifier()
}'
print(is_valid_var('_30_names'))
print(is_valid_var('30_names'))
print(is_valid_var('names'))



# No 5
def most_spoken_languages(num):
    languages = []
    for countries in country_data:
        for key in countries:
            if key == 'languages':
                languages += countries[key]

    unique_languages = list(set(languages))

    lang_data = []
    for u_lang in unique_languages:
        count = 0
        for lang in languages:
            if u_lang == lang:
                count += 1
        lang_data.append((count,u_lang))
    lang_data.sort(reverse=True)
    return lang_data[:num]

print(most_spoken_languages(10))

def most_populated_countries(num):
    country_population = {}
    for countries in country_data:
        for key in countries:
            if key == 'population':
                country_population[countries['name']] = countries[key]

    print(country_population)
    print('\n\n\n')

    top_country_population = []

    for _ in range(0,num):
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
        top_country_population.append((max_value,country))
        country_population.pop(country)
    return top_country_population
print(most_populated_countries(20))
