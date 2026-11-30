import os
from random import random, randint
import string
import math
from statistics import *
import sys
from mymodule import generate_full_name as gen_name

#          ╭──────────────────────────────────────────────────────────╮
#          │        Import Fuctions from a Module and Renaming        │
#          ╰──────────────────────────────────────────────────────────╯


print(gen_name('Sushant', 'Thapa'))


#          ╭──────────────────────────────────────────────────────────╮
#          │                        OS Module                         │
#          ╰──────────────────────────────────────────────────────────╯


# os.mkdir('sushant_30_days_of_python')
print(os.getcwd())


#          ╭──────────────────────────────────────────────────────────╮
#          │                        Sys Module                        │
#          ╰──────────────────────────────────────────────────────────╯

print(f'Welcome {sys.argv[1]}. Enjoy {sys.argv[2]} challenge!')
print(sys.path)
print(sys.maxsize)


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
#          │                    Exercises: Level 2                    │
#          ╰──────────────────────────────────────────────────────────╯


