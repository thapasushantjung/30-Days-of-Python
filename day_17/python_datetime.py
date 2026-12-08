from datetime import datetime
from os import wait
#          ╭──────────────────────────────────────────────────────────╮
#          │                     Python datetime                      │
#          ╰──────────────────────────────────────────────────────────╯

# Getting datetime Information

now = datetime.now()
print(now)
day = now.day
month = now.month
year = now.year
hour = now.hour
minute = now.minute
second = now.second
timestamp = now.timestamp()
print(day, month, year, hour, minute, second)
print('timestamp', timestamp)


#          ╭──────────────────────────────────────────────────────────╮
#          │          Formatting Date Output Using strftime           │
#          ╰──────────────────────────────────────────────────────────╯

# from datetime import datetime
# new_year = datetime(2020, 1, 1)
# print(new_year)
# day = new_year.day
# month = new_year.month
# year = new_year.year
# hour = new_year.hour
# minute = new_year.minute
# second = new_year.second
# print(day, month, year, hour, minute)
# print(f'{day}/{month}/{year}, {hour}:{minute}')

now = datetime.now()
t = now.strftime('%H:%M:%S')
print('time:', t)
time_one = now.strftime("%m/%d/%Y, %H:%M:%S")
print('time one:', time_one)
time_two = now.strftime("%d/%m/%Y, %H:%M:%S")
print('time two:', time_two)


#          ╭──────────────────────────────────────────────────────────╮
#          │              String to Time Using strptime               │
#          ╰──────────────────────────────────────────────────────────╯

date_string = '8 december, 2026'
date_object = datetime.strptime(date_string, "%d %B, %Y")
print(date_object)

#          ╭──────────────────────────────────────────────────────────╮
#          │                 Using date from datetime                 │
#          ╰──────────────────────────────────────────────────────────╯

from datetime import date
d = date(2020, 1, 1)
print(d)

today = date.today()
print('Current year:', today.year)
print('Current month:', today.month)
print('Current day:', today.day)

#          ╭──────────────────────────────────────────────────────────╮
#          │              Time Objects to Represent Time              │
#          ╰──────────────────────────────────────────────────────────╯

from datetime import time

a = time()
print(a)

b = time(10, 30, 50)
print(b)


#          ╭──────────────────────────────────────────────────────────╮
#          │          Difference Between Two Points in Time           │
#          ╰──────────────────────────────────────────────────────────╯

today = datetime.now()
new_year = datetime(2027, 1, 1, 0, 0, 0)
diff =new_year - today
print('Time left for new year:', diff)


#          ╭──────────────────────────────────────────────────────────╮
#          │  Difference Between Tow Points in Time Using timedelta   │
#          ╰──────────────────────────────────────────────────────────╯

from datetime import timedelta
t1 = timedelta(weeks=12, days = 10, hours=4, seconds=20)
t2 = timedelta(days=7, hours=5, minutes=3, seconds=30)
t3 = t1 - t2
print('t3 =', t3)



#          ╭──────────────────────────────────────────────────────────╮
#          │                    Exercises: Day 16                     │
#          ╰──────────────────────────────────────────────────────────╯

# No 1

current_time = datetime.now()
print(current_time.day,current_time.month,current_time.year, current_time.hour, current_time.minute, current_time.timestamp())


# No 2
current_date = current_time.strftime('%m/%d/%Y, %H:%M:%S')
print(current_date)

# No 3
today_date = '8 December, 2026'
print(datetime.strptime(today_date, '%d %B, %Y'))

# No 4
current_time = datetime.now()
new_year = datetime(2027, 1, 1, 0, 0, 0)
diff1 = new_year - current_time
print(diff1)

# No 5
print(current_time.timestamp())
cus_date = datetime(1970, 1, 1)
print(current_time - cus_date)


