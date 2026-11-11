#          ╭──────────────────────────────────────────────────────────╮
#          │                  creating a Dictionary                   │
#          ╰──────────────────────────────────────────────────────────╯


empty_dict = {}
print(type(empty_dict))
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}

person = {
        'first_name':'Sushant',
        'last_name':'Thapa',
        'age':23,
        'country':'Nepal',
        'is_married':False,
        'skills':['Python'],
        'address':{
            'street':'Tinkune Chowk,Birendranagar-12',
            'zipcode':'21700'
            }
        }

#          ╭──────────────────────────────────────────────────────────╮
#          │                    Dictionary Length                     │
#          ╰──────────────────────────────────────────────────────────╯

print(len(person))

#          ╭──────────────────────────────────────────────────────────╮
#          │                Accessing Dictionary Items                │
#          ╰──────────────────────────────────────────────────────────╯


person = {
        'first_name':'Sushant',
        'last_name':'Thapa',
        'age':23,
        'country':'Nepal',
        'is_married':False,
        'skills':['Python'],
        'address':{
            'street':'Tinkune Chowk,Birendranagar-12',
            'zipcode':'21700'
            }
        }
print(person['first_name'])
print(person['address'])


#          ╭──────────────────────────────────────────────────────────╮
#          │               Adding Items to a Dictionary               │
#          ╰──────────────────────────────────────────────────────────╯


person['height'] = '5\'3'
print(person)
print(person['height'])


#          ╭──────────────────────────────────────────────────────────╮
#          │             Modifying Items in a Dictionary              │
#          ╰──────────────────────────────────────────────────────────╯


person = {
        'first_name':'Sushant',
        'last_name':'Thapa',
        'age':23,
        'country':'Nepal',
        'is_married':False,
        'skills':['Python'],
        'address':{
            'street':'Tinkune Chowk,Birendranagar-12',
            'zipcode':'21700'
            }
        }
person['age'] = 'Twenty Three'
print(person)

#          ╭──────────────────────────────────────────────────────────╮
#          │              Checking Keys in a Dictionary               │
#          ╰──────────────────────────────────────────────────────────╯



person = {
        'first_name':'Sushant',
        'last_name':'Thapa',
        'age':23,
        'country':'Nepal',
        'is_married':False,
        'skills':['Python'],
        'address':{
            'street':'Tinkune Chowk,Birendranagar-12',
            'zipcode':'21700'
            }
        }

print('first_name' in person)
print('laptop' in person)


#          ╭──────────────────────────────────────────────────────────╮
#          │      Removing Key and Value Pairs from a Dictionary      │
#          ╰──────────────────────────────────────────────────────────╯


person = {
        'first_name':'Sushant',
        'last_name':'Thapa',
        'age':23,
        'country':'Nepal',
        'is_married':False,
        'skills':['Python'],
        'address':{
            'street':'Tinkune Chowk,Birendranagar-12',
            'zipcode':'21700'
            }
        }

person.pop('first_name')
print(person)

person.popitem()
print(person)

del person['last_name']
print(person)


#          ╭──────────────────────────────────────────────────────────╮
#          │          Changing Dictionary to a List of Items          │
#          ╰──────────────────────────────────────────────────────────╯

print('\n')
person = {
        'first_name':'Sushant',
        'last_name':'Thapa',
        'age':23,
        'country':'Nepal',
        'is_married':False,
        'skills':['Python'],
        'address':{
            'street':'Tinkune Chowk,Birendranagar-12',
            'zipcode':'21700'
            }
        }

print(person.items())

#          ╭──────────────────────────────────────────────────────────╮
#          │                  Clearing a Dictionary                   │
#          ╰──────────────────────────────────────────────────────────╯


person = {
        'first_name':'Sushant',
        'last_name':'Thapa',
        'age':23,
        'country':'Nepal',
        'is_married':False,
        'skills':['Python'],
        'address':{
            'street':'Tinkune Chowk,Birendranagar-12',
            'zipcode':'21700'
            }
        }

person.clear()
print(person)

#          ╭──────────────────────────────────────────────────────────╮
#          │                  Deleting a Dictionary                   │
#          ╰──────────────────────────────────────────────────────────╯


del person
print('\n')

#          ╭──────────────────────────────────────────────────────────╮
#          │                    Copy a Dictionary                     │
#          ╰──────────────────────────────────────────────────────────╯


person = {
        'first_name':'Sushant',
        'last_name':'Thapa',
        'age':23,
        'country':'Nepal',
        'is_married':False,
        'skills':['Python'],
        'address':{
            'street':'Tinkune Chowk,Birendranagar-12',
            'zipcode':'21700'
            }
        }

person2 = person.copy()
print(person2)

#          ╭──────────────────────────────────────────────────────────╮
#          │            Getting Dictionary Keys as a List             │
#          ╰──────────────────────────────────────────────────────────╯



person = {
        'first_name':'Sushant',
        'last_name':'Thapa',
        'age':23,
        'country':'Nepal',
        'is_married':False,
        'skills':['Python'],
        'address':{
            'street':'Tinkune Chowk,Birendranagar-12',
            'zipcode':'21700'
            }
        }

values = person.values()
print(values)
print(type(values))


#          ╭──────────────────────────────────────────────────────────╮
#          │                     Exercise: Day 8                      │
#          ╰──────────────────────────────────────────────────────────╯

dog = {}
print(type(dog))

dog['name'] = 'Oden'
dog['color'] = 'Black'
dog['legs']= 4
dog['age'] = 6
print(dog)

student = {
        'frist_name' : 'Sushil',
        'last_name' : 'Pandey',
        'gender' : 'Male',
        'age' : 22,
        'marital status' : False,
        'skills' : ['Python', 'Java'],
        'country' : 'Nepal',
        'city' : 'Dhanghadi',
        'address' : 'Kailali Village'
        }

print('\n',student)
print(len(student),'\n')

print(student['skills'])
print(type(student['skills']))


student['skills'] = {'Python', 'Java', 'JavaScript', 'React'}
print(student,'\n')

print(student.keys(),'\n')

print(student.values(),'\n')

print(student.items(),'\n')

student.pop('skills')
print(student)

del student

# print(student)
