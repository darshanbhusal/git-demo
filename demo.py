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


first_name, last_name = input(
    "Enter your first and last name, separated by a single space: "
).split(" ")
