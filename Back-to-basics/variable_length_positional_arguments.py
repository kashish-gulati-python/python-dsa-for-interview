def fun1(*args):
    print(args)

fun1(2,4,'a', True) # Output: (2, 4, 'a', True)

def fun2(*args, a=1, b=2): # a and b are keyword only arguments
    print(args, a, b)

fun2(10, 20, 30, 40) # Output: (10, 20, 30, 40) 1 2
fun2(10, 20, a=30, b=40) # Output: (10, 20) 30 40

def fun3(a, b, *args): # a and b are positional only arguments
    print(a, b, args)

fun3(10, 20, 30) # Output: 10 20 (30,)
fun3(10, 20, 30, 40, 50) # Output: 10 20 (30, 40, 50)
# fun1(a=10, b=20, 30, 40, 50) # Error: Keyword must be on left-hand side

def fun4(*args, a, b): # a and b are keyword only arguments
    print(a, b, args)

# fun4(10, 20, 30, 40, 50) # Error: a and b are keyword only arguments
fun4(10, 20, 30, a=40, b=50) # Output: 40 50 (10, 20, 30)

def fun5(*args):
    print(args, len(args))

fun5([2,4,'a', True]) # Output: ([2, 4, 'a', True],) 1

def fun6(*args):
    print(args, len(args))

fun6(*[2,4,'a', True]) # Output: (2, 4, 'a', True) 4 (Unpacking actual arguments)

"""
*args is used as variable length positional arguments
Tuple is created for variable length positional arguments
"""