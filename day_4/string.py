from ast import compare
from typing import ContextManager


letter = 'p'
print(letter)
print(len(letter))

greeting = 'Hello, World!'
print(greeting)
print(len(greeting))

sentence = "I hope you are enjoying 30 days of Python Challenge"
print(sentence)
print(len(sentence))


multiline_string = '''I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python.'''
print(multiline_string)
print(len(multiline_string))

# Another way of doing the same thing

multiline_string_1 = """I as a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python."""
print(multiline_string_1)
print(len(multiline_string_1))

# String Concatenation

first_name = 'Sushant'
last_name = 'Thapa'
space = ' '
fullname = first_name + space + last_name
print(fullname)
print(len(fullname))
print(first_name)
print(len(first_name))
print(last_name)
print(len(last_name))
print(space)
print(len(space))


# Escape Sequences in Strings

print("next\nline")
print("next\ttab")
print('\\')
print("\'")
print('\"')


print("I hope everyone is enjoying the Python Challenge. \nAre you?") # line break
print('Days\tTopics\tExercises')
print('Day 1\t5\t5')
print('Day 2\t6\t20')
print('Day 3\t5\t23')
print('Day 4\t1\t35')
print('This is a backslash symbol (\\)')
print('In every programming language it starts with \"Hello, World!\"')

first_name = 'Sushant'
last_name = 'Thapa'
language = 'Python'
formatted_string = 'I am {} {}, I teach {}'.format(first_name,last_name,language)
print(formatted_string)

a = 4
b = 3

print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a,b,a-b))
print('{} * {} = {}'.format(a,b,a*b))
print('{} / {} = {}'.format(a,b,a/b))
print('{} % {} = {}'.format(a, b, a % b))
print('{} // {} = {}'.format(a, b, a // b))
print('{} ** {} = {}'.format(a, b, a ** b))


# String Interpolation / f-Strings

print(f'{a} + {b} = {a + b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} / {b} = {a / b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')


# Unpacking Characters

language = 'Python'
a,b,c,d,e,f = language
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)


# Accessing Characters in Strings by Index

language = 'Python'
first_letter = language[0]
print(first_letter)
second_letter = language[1]
print(second_letter)
last_index = len(language) -1
print(last_index)
last_letter = language[last_index]
print(last_letter)

print(language[-1])
print(language[-2])


first_three = language[0:3]
print(first_three)
last_three= language[3:6]
print(last_three)

last_three = language[3:]
print(last_three)

greeting = 'Hello, World!'
print(greeting[::-1])

# Skipping characters while slicing

language = 'Python'
pto = language[0:6:2] # [0-> start index: 6-> end index: 2: steps]
print(pto)

# String Methods

challenge = 'thirty days of python'

print(challenge.capitalize())

print(challenge.count('y'))
print(challenge.count('y' ,7 ,14))
print(challenge.count('th'))

print(challenge.endswith('on'))
print(challenge.endswith('ion'))


th = 'Name\tAge'
t1 = 'Sushant\t23'
t2 = 'Samrat\t8'

print(th.expandtabs())
print(t1.expandtabs())
print(t2.expandtabs())

print(challenge.find('y'))

print(challenge.rfind('y'))

print(challenge.index('da'))
# print(challenge.index('da',9))


print(challenge.rindex('h'))
# print(challenge.rindex('h',4,6))


print(challenge.isalnum())
challenge = 'ThirtyDaysPython'
print(challenge.isalpha())
challenge = '00ThirtyDaysPython'
print(challenge.isalpha())


challenge = 'ThirtyDaysPython'
print(challenge.isdecimal())
challenge = '123'
print(challenge.isdecimal())

challenge = '30DaysOfPython'
print(challenge.isidentifier())
challenge = 'DaysOfPython'
print(challenge.isidentifier())

challenge = 'Hello World'
print(challenge.isupper())
challenge = '30 days of python'
print(challenge.islower())

challenge = "30 Days of Python"
print(challenge.isupper())

challenge = ' 30 DAYS OF PYTHON'
print(challenge.isupper())

web_tech =['HTML', 'JavaScript', 'React']
result = ' '.join(web_tech)
print(result)

web_tech = ['HTML','CSS','JavaScript','React']
result = '#'.join(web_tech)
print(result)

challenge = 'athirty days of pyoooooooooooooothoonnn'
print(challenge.strip('noth'))

challenge = 'thirty days of python'
print(challenge.replace('python','coding'))


challenge = 'thirty days of python'
print(challenge.split())


print(challenge.title())

challenge = 'Thirty Days of Python'
print(challenge.swapcase())

challenge = 'tHIRTY dAYS oF pYTHON'
print(challenge.swapcase())

challenge = 'thirty days of python'

print(challenge.startswith('thirty'))


 # TODO: Exercises - Day 4

print('Thirty'+ ' ' + 'Days' + ' ' + 'Of' + ' ' + 'Python')

print('Coding' + ' ' + 'for' + ' ' + 'All')

company = "Coding for ALl"

print(company)

print(len(company))

print(company.upper())

print(company.lower())

print(company.capitalize())

print(company.title())

print(company.swapcase())

print(company[0:6])

print(company.startswith('Coding'))

company = 'Coding for Everyone'
print(company.replace('Coding','Python').replace('Everyone','All'))

print(company.split(' '))

print("Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon".split(','))

print(company[0])

print(company[-1])

company = 'Coding for All'
print(company[10])

print(''.join(word[0].upper() for word in 'Python For Everyone'.split(' ')))

print(''.join(word[0].upper() for word in 'Coding For All'.split(' ')))

print('Coding For All'.index('C'))
print('Coding For All'.index('F'))
print('Coding For All'.index('l'))
print('Coding For All'.rfind('l'))


print('You cannot end a sentence with because because because is a conjunction'.find('because'))
print('You cannot end a sentence with because because because is a conjunction'.rfind('because'))
print('You cannot end a sentence with because because because is a conjunction'[31:54])

print('Coding For All'.startswith('Coding'))
print('Coding For All'.endswith('coding'))

print(' Coding For All '.strip())

print('30DaysOfPython'.isidentifier())
print('thirty_days_of_python'.isidentifier())

libs = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(' # '.join(libs))

print('I am enjoying this challenge.\nI just wonder what is next.')

print('Name\tAge\tCountry\tCity\nSushant\t23\tNepal\tSurkhet'.expandtabs())

print('radius = {}\narea = {} * radius ** {}\nThe area of a circle with radius {} is {} meters square.'.format(10,3.14,2,10,314))


a = 8
b = 6

print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a,b,a-b))
print('{} * {} = {}'.format(a,b,a*b))
print('{} / {} = {}'.format(a,b,a/b))
print('{} % {} = {}'.format(a, b, a % b))
print('{} // {} = {}'.format(a, b, a // b))
print('{} ** {} = {}'.format(a, b, a ** b))

