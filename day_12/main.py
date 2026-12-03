import os
from random import random, randint, shuffle
import string
import math
from statistics import *
import sys
import mymodule
#          ╭──────────────────────────────────────────────────────────╮
#          │        Import Fuctions from a Module and Renaming        │
#          ╰──────────────────────────────────────────────────────────╯


print(mymodule.generate_full_name('Sushant', 'Thapa'))


#          ╭──────────────────────────────────────────────────────────╮
#          │                        OS Module                         │
#          ╰──────────────────────────────────────────────────────────╯


# os.mkdir('sushant_30_days_of_python')
print(os.getcwd())


#          ╭──────────────────────────────────────────────────────────╮
#          │                        Sys Module                        │
#          ╰──────────────────────────────────────────────────────────╯

# print(f'Welcome {sys.argv[1]}. Enjoy {sys.argv[2]} challenge!')
# print(sys.path)
# print(sys.maxsize)


#          ╭──────────────────────────────────────────────────────────╮
#          │                    Statistics Module                     │
#          ╰──────────────────────────────────────────────────────────╯

ages = [20, 20, 4, 24, 25, 22, 26, 20, 23, 22, 26]
print(mean(ages))
print(median(ages))
print(mode(ages))
print(stdev(ages))


#          ╭──────────────────────────────────────────────────────────╮
#          │                       Math Module                        │
#          ╰──────────────────────────────────────────────────────────╯


print(math.pi)
print(math.sqrt(2))
print(math.pow(2,3))
print(math.floor(9.81))
print(math.ceil(9.81))
print(math.log10(100))


#          ╭──────────────────────────────────────────────────────────╮
#          │                      String Module                       │
#          ╰──────────────────────────────────────────────────────────╯

print(string.ascii_letters)
print(string.digits)
print(string.punctuation)


#          ╭──────────────────────────────────────────────────────────╮
#          │                      Random Mudule                       │
#          ╰──────────────────────────────────────────────────────────╯

print(random)
print(randint(5,20))

#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Level 1                    │
#          ╰──────────────────────────────────────────────────────────╯

# No 1
print(mymodule.generate_user_name())


# No 2
# print(mymodule.user_id_gen_by_user())

# No 3
print(mymodule.rgb_color_gen())


#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Level 2                    │
#          ╰──────────────────────────────────────────────────────────╯

# No 1
print(mymodule.list_of_hexa_colors(20))


# No 2
print(mymodule.list_of_rgb_colors(50))

# No 3
print(mymodule.generate_colors('hexa', 3))
print(mymodule.generate_colors('rgb', 5))


#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Level 3                    │
#          ╰──────────────────────────────────────────────────────────╯

# No 1
print(mymodule.shuffle_list([1,2,3,4,5,6]))

# No 2
print(mymodule.rand_list_svn())


