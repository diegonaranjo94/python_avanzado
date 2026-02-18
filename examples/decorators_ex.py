""""""

#### Case 1: normal decorators
print("Case 1: normal decorators \n")

def make_upper(func):
    def wrapper():
        return func().upper()
    return wrapper

def python_greeting_1():
    return "Hello, Python!"

greetings = python_greeting_1()
print(greetings)

@make_upper
def python_greeting_2():
    return "Hello, Python2!"

greetings_2 = python_greeting_2()
print(greetings_2)


#### Case 2: decorators with arguments
print("\nCase 2: decorators with arguments \n")

def multiply_results(arg3):
    def inner_decorator(func):
        def wrapper(arg1, arg2):
            result = func(arg1, arg2)
            return result * arg3
        return wrapper
    return inner_decorator

def sum_num_1(arg1, arg2):
    return arg1 + arg2

sum_1 = sum_num_1(2, 3)
print(sum_1)

@multiply_results(10)
def sum_num_2(value1, value2):
    return value1 + value2

sum_2 = sum_num_2(2, 3)
print(sum_2)

### Case 3: decorators with *args and **kwargs
print("\nCase 3: decorators with *args and **kwargs \n")

def multiply_results(*args_parent):
    def inner_decorator(func):
        def wrapper(*args):
            multiplier = sum(args_parent)
            return func(*args) * multiplier
        return wrapper
    return inner_decorator

@multiply_results(3, 4, 5)
def sum_num_2(*args):
    return sum(args)

sum_2 = sum_num_2(2, 3)
print(sum_2)

#### Case 4: decorators documentation
print("\nCase 4: decorators documentation \n")

print(sum_num_2.__doc__)