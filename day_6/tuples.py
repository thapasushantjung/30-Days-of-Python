
#          ╭──────────────────────────────────────────────────────────╮
#          │                     Creating a Tuple                     │
#          ╰──────────────────────────────────────────────────────────╯

exmpty_tuple = ()
exmpty_tuple = tuple()



tpl = ('item1', 'item2', 'item3')

fruits = ('banana', 'orange', 'mango', 'lemon')

tpl = ('item1', 'item2', 'item3')

print(len(tpl))

#          ╭──────────────────────────────────────────────────────────╮
#          │                   Accesing Tuple Items                   │
#          ╰──────────────────────────────────────────────────────────╯

tpl = ('item1', 'item2', 'item3')
first_item = tpl[0]
last_item = tpl[-1]
print(first_item)
print(last_item)

#          ╭──────────────────────────────────────────────────────────╮
#          │                      Slicing Tuples                      │
#          ╰──────────────────────────────────────────────────────────╯


tpl = ('item1', 'item2', 'item3', 'item4')
all_items = tpl[0:4]
print(all_items)
all_items = tpl[:]
print(all_items)
middle_two_items = tpl[1:3] # does not include item at index 3

fruits = ('banana', 'orange', 'mango', 'lemon')
all_fruits = fruits[:]
print(all_fruits)
orange_mango = fruits[1:3]
print(orange_mango)
orange_and_rest = fruits[1:]
print(orange_and_rest)

#          ╭──────────────────────────────────────────────────────────╮
#          │                 Changing Tuples to Lists                 │
#          ╰──────────────────────────────────────────────────────────╯

tpl = ('item1', 'item2', 'item3', 'item4')
lst = list(tpl)

fruits = ('banana', 'orange', 'mango', 'lemon')
fruit_lst = list(fruits)
print(fruit_lst)
fruit_lst[0]= 'apple'
print(fruit_lst)

#          ╭──────────────────────────────────────────────────────────╮
#          │                        Exercise 1                        │
#          ╰──────────────────────────────────────────────────────────╯

# Create an empty tuple

tpl = ()
tpl = tuple()

brothers = ('Samrat', 'Prashant')
sisters = ('Simran', 'Sujan')
siblings = brothers + sisters
print(siblings)
print(len(siblings))
print('Simran' in sisters) 
print('Simran' in siblings) 
family_members = ('Parbati', 'Jayanti') + siblings
print(family_members)


# Unpack siblings and parentws from family_members
siblings = family_members[2:]
print(siblings)


