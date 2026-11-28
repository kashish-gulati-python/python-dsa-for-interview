def fun1(**kwargs):
    print(kwargs)

fun1(a=10, b='a', y=True, z=2.15) # Output: {'a': 10, 'b': 'a', 'y': True, 'z': 2.15}

# def fun2(**kwargs, a, b): Error: arguments not allowed after **kwargs
#     print(kwargs, a, b)

# def fun3(**kwargs, a=1, b=2): Error: arguments not allowed after **kwargs
#     print(kwargs, a, b)

def fun4(a, b, **kwargs): # a and b can be positional or keyword
    print(kwargs, a, b)

fun4(a=10, b=20, c=30, d=40) # Output: {'c': 30, 'd': 40} 10 20
fun4(10, 20, c=30) # Output: {'c': 30} 10 20

def fun5(*args, a, b, **kwargs): # *args must be on left of **kwargs. a and b are in between *args and **kwargs so they are keyword-only
    print(args, a, b, kwargs)

fun5(10, 20, 30, c=40, d=50) # Error: a, b are keyword-only arguments

"""
**kwargs is used as variable length keyword arguments
Dictionary is created for variable length keyword arguments
"""