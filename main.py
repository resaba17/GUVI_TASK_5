#QUESTION 1:Filter adults and get names
#list of dictionaries
#filter age >=18
#get only names
#print result
people = [ {"name": "Ravi" , "age": 18},
           {"name": "Anu" , "age": 19},
           {"name": "John" , "age": 30},
           {"name": "Liran", "age": 15}]
adults = list(filter(lambda person: person["age"] >=18, people))
adult_names = list(map(lambda person: person["name"], adults))

print("Adult names:", adult_names)
#
#QUESTION 2: Product of numbers 
# list of numbers
#reduce logic
#print result
from functools import reduce 
numbers = [1, 2, 3, 4]
product = reduce(lambda a,b: a*b, numbers)

print("product of numbers:", product)
#
#QUESTION 3: Square of even numbers
#Start with a list of numbers
#Keep only even numbers
#Square those even numbers
#Store the result in a new list
#Print the result
numbers = [1,2,3,4,5,6]
is_even = lambda x: x % 2 ==0
even_squares = [number * number for number in numbers if is_even(number)]

print("Squares of even numbers:",even_squares)
#
#QUESTION 4: Check if string is a number
#Create a lambda function
#Give it a string
#Check if it is a number
#Print the result
is_number = lambda s: s.isdigit()
value1 = "123"
value2 = "abc"

print("Is '123' a number?", is_number(value1))
print("Is 'abc' a number?", is_number(value2))
#
#QUESTION 5: Extract year, month, and day
#Import datetime
#Create a datetime object
#Extract year, month, day
#Print the results
from datetime import datetime
current_date = datetime.now()
year = current_date.year
month = current_date.month
day = current_date.day

print("Year:", year)
print("Month:",month)
print("Date:", day)
#
#QUESTION 6: Fibnacci series
# Decide how many terms(n)
# Start the series with [0,1]
# Use a lambda to calculate the next number
# Keep adding numbers until you reach (n)
# Print the result
n = 7
fibonacci = [0,1]
next_fib = lambda a , b: a + b 
while len(fibonacci) < n:
    fibonacci.append(next_fib(fibonacci[-1], fibonacci[-2]))
    
print("Fibonacci series:", fibonacci)





