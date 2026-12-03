import string
import random
def generate_full_name(firstname, lastname):
    return firstname + ' ' + lastname

alphabet = string.ascii_letters + string.digits

def generate_user_name():
    user_name = ''.join(random.choice(alphabet) for _ in range(6))
    return user_name

def user_id_gen_by_user():
    no_of_char = int(input('Enter the length of characters: '))
    no_of_ids = int(input('No of IDs: '))
    overall = ''
    for _ in range(no_of_ids):
        user_name =''.join(random.choice(alphabet) for _ in range(no_of_char))
        overall += '#' + user_name + '\n'
    return overall

def rgb_color_gen():
    red = random.randint(0, 255)
    green = random.randint(0, 255)
    blue = random.randint(0, 255)
    return f'rgb({red},{green},{blue})'


def list_of_hexa_colors(num):
    hexa_alphabet = 'abcdef' + string.digits
    list_hexa = []
    for _ in range(0,num):
        color = ''.join(random.choice(hexa_alphabet) for _ in range(6))
        list_hexa.append('#'+color)
    return list_hexa

def list_of_rgb_colors(num):
    list_rgb = []
    for _ in range(0,num):
        list_rgb.append(rgb_color_gen())
    return list_rgb

def generate_colors(typ,num):
    if typ.lower() == 'hexa':
        return list_of_hexa_colors(num)
    elif typ.lower() == 'rgb':
        return list_of_rgb_colors(num)
    else:
        return 'Not correct type'

def shuffle_list(lst):
    print(type(lst))
    shuffled = random.sample(lst,len(lst))
    shuffled = shuffled.copy()
    return shuffled


def rand_list_svn():
    nums = random.sample(range(10),7)
    return nums
