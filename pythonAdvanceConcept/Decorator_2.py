def repeat(num_times):
    def decorator_repeat(func):
        def wrapper(a):
            for _ in range(num_times):
                result = func(a)
            return result
        return wrapper
    return decorator_repeat 
@repeat(num_times=3)
def greet(name):
    print(f"Hello, {name}!")
greet("Alice")