import math
from warnings import warn

age = 23

height = 5.3

cmplx = 23 + 5j

base = int(input("enter the base of the triangle: ")) 

height = int(input("Enter the height of the triangle: ")) 

print("The height of the triangle is",0.5 * base * height)

a = float(input("Enter the side a of a triangle: "))

b = float(input("Enter the side b of a triangle: "))

c = float(input("Enter the side c of a triangle: "))

print("The perimeter of the triangle is", a + b + c)

length = float(input("Enter the length of a reactangle: "))

width = float(input("Enter the width of a reactangle: "))

print("The area of the circle is", length * width)

print("The perimeter of the circle is", 2 * (length + width))

radius = float(input("Enter the radius of a circle: "))

print("The area of the circle is",3.14 * radius * radius)

print("The perimeter of the circle is",2*3.14*radius)

print("The x-intercept of y= 2x -2 is",2-2)

print("The y-intercept of y = 2x -2 is",2 /2)

# 9. Slope is (m= y2-y1/x2-x1). Find the slope and Euclidean distance between point (2, 2) and point (6, 10)

print("The slope of point (2, 2) and point (6, 10) is",((10-2)/(6-2)))

print("The Euclidean distance of point (2, 2) and point (6, 10) is",math.sqrt(((10-2)**2/(6-2)**2)))

print( (2/2) ==((10-2)/(6-2)) )


x= -100
y = 1
while y!=0:
    y = x**2 + 6*x + 9
    if(y==0):
        print("y is 0 at x=",x)
    else:
        x += 1;

difference = len("python") - len("dragon")

if not difference:
    print("They aren't equal")
else:
    print("They are equal")

if "on" in "python" and "on" in "dragon":
    print("on is present in both python and dragon")
else:
    print("on is not present in both python and dragon")

if "jargon" in "This course is full of jargon":
    print("Jargon word is present")
else:
    print("Jargon word is not present")

inp_num = int(input("Enter the number to check even/odd: "))

if inp_num % 2 == 0:
    print("It's even number")
else:
    print("It's odd number.")

if 7//3 == int(2.7):
    print("It's equal")
else:
    print("It's not equal")

if type('10') == type(10):
    print("They aren't equal")

if int(9.8) == 10:
    print("It's equal")

hours = int(input("Enter hours: "))

rate = int(input("Enter rate per hour"))

print("Your weekly earning is",hours * rate)

years_lived = int(input("Enter number of years you have lived: "))

print("You have lived for",years_lived*12*30*24*60*60,"seconds.")

print("1 1 1 1 1")
print("2 1 2 4 8")
print("3 1 3 9 27")
print("4 1 4 16 64")
print("5 1 5 25 125")
