a = lambda x:x**2
print(a(2)) # Output: 4

b = lambda x,y:x+y
print(b(3,5)) # Output: 8

# check if a string has 'a'
c = lambda s: 'a' in s
print(c('hello')) # Output: False

# odd or even
d = lambda x: 'even' if x%2==0 else 'odd'
print(d(8)) # Output: even

"""
A regular function (def) is a named statement that supports complex, multi-line logic, reusable
while a lambda function (lambda) is an anonymous, non-reusable, single-expression function designed for short, one-off operation

When use a lambda function?
They are used with HOF

What is HOF?
In Python, a higher-order function is a function that does at least one of the following:
takes one or more functions as arguments, or returns a function as its result
Example: map, filter, reduce -- because each one accepts another function as an argument to process elements in a collection
"""

def square(x):
    return x**2

# this is HOF
def transform(f, L):
    output = []
    for i in L:
        output.append(f(i))
    return output

L = [1,2,3,4,5]
print(transform(square, L)) # Output: [1, 4, 9, 16, 25]
# but what is I want cube of power of 4? use lambda instead.
print(transform(lambda x: x**2, L)) # Output: [1, 4, 9, 16, 25]
print(transform(lambda x: x**3, L)) # Output: [1, 8, 27, 64, 125]

print(list(map(lambda x: x**2, [1,2,3,4]))) # Output: [1, 4, 9, 16]
print(list(map(lambda x: 'even' if x%2==0 else 'odd', [1,3,2,3,4,7,8]))) # Output: ['odd', 'odd', 'even', 'odd', 'even', 'odd', 'even']

print(list(filter(lambda x: x>5, [2,5,6,3,8]))) # Output: [6, 8]
print(list(filter(lambda x: x.startswith('a'), ['apple', 'guava', 'banana', 'anar']))) # Output: ['apple', 'anar']

from functools import reduce

print(reduce(lambda x,y: x+y, [1,2,3,4,5])) # Output: 15
print(reduce(lambda x,y: x if x<y else y, [18, 34, 29, 91, 59, 12, 43, 9])) # Output: 9