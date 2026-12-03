#          ╭──────────────────────────────────────────────────────────╮
#          │                    List Comprehension                    │
#          ╰──────────────────────────────────────────────────────────╯


language = 'Python'

lst = [i for i in language]

print(lst)


numbers = [i for i in range(11)]
print(numbers)


numbers = [i*i for i in range(11)]
print(numbers)

tuples = [(i,i*i) for i in range(11)]
print(tuples)


# List Comprehension combined with if expression

even_numbers = [i for i in range(21) if i % 2 == 0]
print(even_numbers)


odd_numbers = [i for i in range(21) if i % 2 != 0]
print(odd_numbers)


list_of_lists = [[1,2,3], [4,5,6],[7,8,9]]

flattened_list = [number for row in list_of_lists for number in row]
print(flattened_list)


#          ╭──────────────────────────────────────────────────────────╮
#          │                     Lambda Function                      │
#          ╰──────────────────────────────────────────────────────────╯


print((lambda param1, param2, param3: param1 + param2 + param3)(1,2,3))

print((lambda x: x**x)(3))


#          ╭──────────────────────────────────────────────────────────╮
#          │         Lambda Function inside Another Function          │
#          ╰──────────────────────────────────────────────────────────╯


def power(x):
    return lambda n : x ** n

print(power(2)(3))



#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Day 13                     │
#          ╰──────────────────────────────────────────────────────────╯


# No 1
numbers = [-4, -3, -2, -1 , 0, 2, 4, 6]
print([num for num in numbers if num <= 0])

# No 2
list_of_lists = [[1,2,3], [4,5,6], [7,8,9]]
print([number for rows in list_of_lists for number in rows])

# No 3
print([(i, i, i**2, i**3, i**4, i**5) for i in range(11)])

# No 4
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
print([[place[0].upper(),place[0].upper()[:3],place[1].upper()] for country in countries for place in country])

# No 5
print([{'country':place[0].upper(), 'city':place[1].upper()} for country in countries for place in country])


# No 6
names = [[('Sushant', 'Thapa')], [('Simran', 'Thapa')],[('Sanam', 'Thapa')], [('Parbati', 'Thapa')]]

# No 7
print([f'{name[0]} {name[1]}' for word in names for name in word])

# No 8
print((lambda m, x, c: m * x + c)(5,2,3))
