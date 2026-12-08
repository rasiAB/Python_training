#A generator is a special type of iterator that produces values one at a time instead of storing all values in memory at once.Generators use the yield keyword.

def my_generator():
    yield 1
    yield 2
    yield 3

gen=my_generator()
print(next(gen))

############
def normal_function():
    return 10
    return 20

def generator_function():
    yield 10
    yield 20

print(normal_function())

for value in generator_function():
    print(value)

####
def even_numbers(n):
    for i in range(2, n + 1, 2):
        yield i

# Example
def even_numbers(n):
    for i in range(2, n + 1, 2):
        yield i

print(list(even_numbers(10)))  # 