import sys

print(sys.version)

x = 5
y = "Hello, World!"

"""
sssssssssssssssssssssssssss
sssssssssssssssssssssssssss
sssssssssssssssssssssssssss
sssssssssssssssssssssssssss
sssssssssssssssssssssssssss
sssssssssssssssssssssssssss
sssssssssssssssssssssssssss
"""


if x > 2:
    print(y)
elif y > 2:
    print(222)


x = 4  # x is of type int
x = "Sally"  # x is now of type str
print(x)


x = 5
y = "John"
X = "John"  # x is now of type
print(type(x))
print(type(y))
print(x)
print(X)


x = "Python"
y = "is"
z = "awesome"
print(x, y, z)


x = 5
y = 10
print(x + y)


x = "awesome"


def myfunc():
    print("Python is " + x)


myfunc()


x = {"sssssssss": ""}

print(x)


a = str("abcdefghijklmnopqrst")
print(a)

b = 111111111111111111j

print(b)


import random

print(random.randint(-10000000000000000, 10000000000000000))


txt = "The best things in life are free!"
print("free" in txt)


a = "Hello, World!"
print(len(a))


for x in "banana":
    print(x)

a = "Hello, World!"
print(a[1])


txt = "The best things in life are free!"
if "expensive" not in txt:
    print("No, 'expensive' is NOT present.")


b = "Hello, World!"
print(b[2:5])


b = "Hello, World!"
print(b[:5])


b = "Hello, World!"
print(b[2:])


b = "Hello, World!"
print(b[-5:-2])


a = "Hello, World!"
print(a.upper())


a = "Hello, World!"
print(a.lower())


a = " Hello, World! "
print(a.strip())  # returns "Hello, World!"


a = "Hello, World!"
print(a.replace("H", "J"))


a = "Hello"
b = "World"
c = a + b
print(c)

a = "Hello"
b = "World"
c = a + " " + b
print(c)


price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)


txt = f"The price is {20 * 59} dollars"
print(txt)


txt = 'We are the so-called "Vikings" from the north.'
print(txt)


newlist = [x for x in range(10)]


print(newlist)


newlist = [x for x in range(10) if x < 5]
print(newlist)


def myfunc(n):
    print(n, abs(n - 50))
    return abs(n - 50)


thislist = [100, 50, 65, 82, 23]
thislist.sort(key=myfunc)
print(thislist)


fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

(green, yellow, *red) = fruits

print(green)
print(yellow)
print(red)
print(fruits)


thisset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}

thisset.update(tropical)

print(thisset)


def myfunc(n):
    return lambda a: a * n


mytripler = myfunc(3)

print(mytripler(11))


def myfunc(n):
    return lambda a: a * n


mydoubler = myfunc(2)
mytripler = myfunc(3)

print(mydoubler(11))
print(mytripler(11))


username = input("Enter username:")
print("Username is: " + username)


price = 49
txt = f"It is very {'Expensive' if price>50 else 'Cheap'}"

print(txt)


import numpy as np
import matplotlib.pyplot as plt

x = np.array([80, 85, 90, 95, 100, 105, 110, 115, 120, 125])
y = np.array([240, 250, 260, 270, 280, 290, 300, 310, 320, 330])

plt.plot(x, y)

plt.title("Sports Watch Data")
plt.xlabel("Average Pulse")
plt.ylabel("Calorie Burnage")

plt.show()
