import string

from Lib import re


print ("Hello, World!")


def square(number):
    return number * number
result = square(5)
print("The square of 5 is:", result)


def fahrenheit(degree_c):
    degree_f = (9/5) * degree_c + 32
    return degree_f

temp_c = 25
temp_f = fahrenheit(temp_c)
print("The temperature in Fahrenheit is:", temp_f)



def print_highest_mark(marks):
    print(max(marks))
def hightest_mark(marks):
    return max(marks)

marks=[78, 92, 85]

top = hightest_mark(marks)
print (top + 5)


s="Hello World!"
print(s.upper())
print(s.lower())
print(s.replace("World", "Python")) 
print (len(s))
print(s.capitalize())
print(s.split(" "))

def greet_user():

    #input first and lastname
    name= input("Enter first & last name separated by single space: ")

    #find the space between first and last name, then slice the string to get first and last name separately, capitalize them and print them in a greeting message.
    space = name.find(" ")

    #capitalize first and last name
    first_name = name[:space].capitalize()
    last_name = name[space + 1:].capitalize()

    #print first and last name in a greeting message
    print(f"Hi {first_name} {last_name}")

greet_user()


name= "isablel "
height= 1.75
s= "Name: {0}, Height: {1:.2f}".format(name, height)
print(s)    





#Temprature conversion from Celsius to Fahrenheit


temperature = input("Enter temperature (e.g. C11): ")

if temperature.startswith("C"):
    while True:
        celsius = float(temperature[1:])
        fahrenheit = (celsius * 9 / 5) + 32
        print("Fahrenheit =", fahrenheit)
        break   
        print("Incorrect format. Please use correct prefix")
else:
    print("Incorrect format. Please use correct prefix")



#Temprature conversion from Fahrenheit to Celsius

temperature = input("Enter temperature (F11): ")

if temperature.startswith("F"):
    while True:
        fahrenheit = float(temperature[1:])
        celsius = (fahrenheit - 32) * 5 / 9
        print("Celsius =", celsius)
        break
        print("Incorrect format. Please use correct prefix")
else:
    print("Incorrect format. Please use correct prefix")


 