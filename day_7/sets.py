#          ╭──────────────────────────────────────────────────────────╮
#          │                      Creating a Set                      │
#          ╰──────────────────────────────────────────────────────────╯



st = set()

st = {'item1', 'item2', 'item3', 'item4'}

fruits = {'banana', 'orange', 'mango', 'lemon'}

print(len(st))

print(len(fruits))

#          ╭──────────────────────────────────────────────────────────╮
#          │                     Checking an Item                     │
#          ╰──────────────────────────────────────────────────────────╯

fruits = {'banana', 'orange', 'mango', 'lemon'}

print("Does set fruits contain mango","mango" in fruits)


#          ╭──────────────────────────────────────────────────────────╮
#          │                  Adding Items to a Set                   │
#          ╰──────────────────────────────────────────────────────────╯

fruits = {'banana', 'orange', 'mango', 'lemon'}
fruits.add('salifa')
fruits.add('passiont')
print(fruits)

st = {'item1', 'item2', 'item3', 'item4'}
st.update(['item5', 'item6', 'item7', 'item8'])
print(st)

fruits = {'banana', 'orange', 'mango','lemon'}
print(fruits)
vegetables = {'tomato', 'potato', 'cabbage', 'onion', 'carrot'}
print(vegetables)
fruits.update(vegetables)
print(fruits)

#          ╭──────────────────────────────────────────────────────────╮
#          │                Removing Items from a Set                 │
#          ╰──────────────────────────────────────────────────────────╯

st = {'item1', 'item2', 'item3', 'item4'}
st.remove('item2')

# pop() method removes a random item from a list and it returns the remvoed item.

print(st.pop())
print(st)

#          ╭──────────────────────────────────────────────────────────╮
#          │                 Clearing Items in a Set                  │
#          ╰──────────────────────────────────────────────────────────╯

st = {'item1', 'item2', 'item3', 'item4'}
print(st)
st.clear()
print('cleared st',st)

#          ╭──────────────────────────────────────────────────────────╮
#          │                      Deleting a Set                      │
#          ╰──────────────────────────────────────────────────────────╯


st = {'item1', 'item2', 'item3', 'item4'}
del st

fruits = {'banana', 'orange', 'mango','lemon'}
del fruits

#          ╭──────────────────────────────────────────────────────────╮
#          │                  Converting List to Set                  │
#          ╰──────────────────────────────────────────────────────────╯

lst = ['item1', 'item2', 'item3', 'item4']
print(lst)
st = set(lst)
print(st)


#          ╭──────────────────────────────────────────────────────────╮
#          │                       Joining Sets                       │
#          ╰──────────────────────────────────────────────────────────╯

st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st3 = st1.union(st2)
print(st3)

fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = {'tomato', 'potato', 'cabbage', 'onion', 'carrot'}
print(fruits.union(vegetables))


st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st1.update(st2)
print(st1)


#          ╭──────────────────────────────────────────────────────────╮
#          │                Finding Intersetion Items                 │
#          ╰──────────────────────────────────────────────────────────╯

st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st3 = st1.intersection(st2)
print(st3)

whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
even_numbers = {0, 2, 4, 6, 8}
only_even_numbers = whole_numbers.intersection(even_numbers)
print(only_even_numbers)


#          ╭──────────────────────────────────────────────────────────╮
#          │              Checking Subset and Super Set               │
#          ╰──────────────────────────────────────────────────────────╯

st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
print(st2.issubset(st1))
print(st1.issubset(st2))
print(st1.issuperset(st2))
print(st2.issuperset(st1))


#          ╭──────────────────────────────────────────────────────────╮
#          │           Checking Difference Between Two Sets           │
#          ╰──────────────────────────────────────────────────────────╯

st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
print(st1.difference(st2))


#          ╭──────────────────────────────────────────────────────────╮
#          │      Finding Symmetric Difference Between Two Sets       │
#          ╰──────────────────────────────────────────────────────────╯

whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
some_numbers = {0, 1, 2, 3, 4, 11, 12, 13, 14, 15}
print(whole_numbers.symmetric_difference(some_numbers))


#          ╭──────────────────────────────────────────────────────────╮
#          │                       Joining Sets                       │
#          ╰──────────────────────────────────────────────────────────╯


st1  = {0, 2, 4, 6, 8}
st2 = {1, 3, 5, 7}
print(st1.isdisjoint(st2))

st1  = {0, 2, 3, 4, 6, 8}
st2 = {1, 3, 5, 7}
print(st1.isdisjoint(st2))

#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Day 7                     │
#          ╰──────────────────────────────────────────────────────────╯


it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]


#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Level 1                    │
#          ╰──────────────────────────────────────────────────────────╯

print(len(it_companies))
it_companies.add('Twitter')
print(it_companies)
it_companies.update({'Claude','AMD', 'Intel'})
print(it_companies)
print(len(it_companies))
# it_companies.pop()
it_companies.remove('Claude')
print(it_companies)
print(len(it_companies))


# remove() method removes an element from a set and so does the discard() but if an element is not present in the set, remove() method throws error but discard() method does nothing.

#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Level 2                    │
#          ╰──────────────────────────────────────────────────────────╯

C = A.union(B)
print(C)

C = A.intersection(B)
print(C)

print(A.issubset(B))
print(A.isdisjoint(B))

print(A.union(B))
print(B.union(A))
print(A.symmetric_difference(B))

del A, B

#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Level 3                    │
#          ╰──────────────────────────────────────────────────────────╯

age_st = set(age)
print(len(age_st))

if len(age_st)> len(age):
    print("Age set length is bigger")
else:
    print("Age list length is bigger")

print("Age set length is bigger") if len(age_st) > len(age) else print("Age list length is bigger")

# The difference between following data types: string, list, tuple and set is:
# String uses "" or '' and is ordered, allows duplicates, can be indexed but is immutable.
# List uses [] and is ordered, allows duplicates, can be indexed and is mutable.
# Tuple uses () is be ordered, allows duplicates, can be indexed but are immutable.
# Set uses {} and isn't ordered, duplicates aren't allowed, can't be indexed and is mutable

sentence = 'I am a teacher and I love to inspire and teach people'

st = set(sentence.split())
print(st)
print(sentence)
print('Length of unique words in above sentense is: ', len(st))
